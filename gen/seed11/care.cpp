// Exact observability-based resubstitution. Input and output use care.py's
// topologically sorted literal stream. Each node may use either output phase.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <random>
#include <string>
#include <vector>
using namespace std;
using Word = uint64_t;
struct Gate {
  int a = 0, b = 0, inv = 0;
};
struct Network {
  int n, N, W;
  vector<int> out, depth, refs, alias;
  vector<Gate> gates;
  vector<vector<Word>> sig, flipped;
  vector<int> changed;
  vector<Word> care;
  mt19937 rng;
  Word get(int lit, int k) const { return sig[lit >> 1][k] ^ (-Word(lit & 1)); }
  Word alt(int lit, int k) const {
    int v = lit >> 1;
    return (changed[v] ? flipped[v] : sig[v])[k] ^ (-Word(lit & 1));
  }
  void simulate(int i) {
    auto [a, b, inv] = gates[i];
    depth[i] = max(depth[a >> 1], depth[b >> 1]) + 1;
    for (int k = 0; k < W; k++)
      sig[i][k] = (get(a, k) & get(b, k)) ^ (-Word(inv));
  }
  void observability(int v) {
    fill(changed.begin(), changed.end(), 0);
    changed[v] = 1;
    for (int k = 0; k < W; k++)
      flipped[v][k] = ~sig[v][k];
    for (int i = v + 1; i < N; i++) {
      if (!refs[i] || alias[i] >= 0)
        continue;
      auto [a, b, inv] = gates[i];
      if (!changed[a >> 1] && !changed[b >> 1])
        continue;
      changed[i] = 1;
      for (int k = 0; k < W; k++)
        flipped[i][k] = (alt(a, k) & alt(b, k)) ^ (-Word(inv));
    }
    fill(care.begin(), care.end(), 0);
    for (int x : out)
      if (changed[x >> 1])
        for (int k = 0; k < W; k++)
          care[k] |= sig[x >> 1][k] ^ flipped[x >> 1][k];
  }
  void deref(int v) {
    if (--refs[v] > 0 || v <= n)
      return;
    deref(gates[v].a >> 1);
    deref(gates[v].b >> 1);
  }
  void replace(int i, int x) {
    // All fanouts have already been processed. References to an alias
    // in live gates are rewritten immediately, so it cannot become a donor.
    refs[x >> 1] += refs[i];
    deref(gates[i].a >> 1);
    deref(gates[i].b >> 1);
    refs[i] = 0;
    alias[i] = x;
    auto swaplit = [&](int &a) {
      if ((a >> 1) == i)
        a = x ^ (a & 1);
    };
    for (int j = i + 1; j < N; j++)
      if (refs[j]) {
        swaplit(gates[j].a);
        swaplit(gates[j].b);
      }
    for (int &a : out)
      swaplit(a);
  }
  // Replace two adjacent gates together. For F = X | (Y & Z), X must
  // imply F. Y and Z need cover only the residual on-set F & !X.
  // Reuse a private input gate as the slot for the product to keep
  // numbering topological and to avoid adding a new live node.
  bool rewrite_pair(int v, int slot, int other, int phase,
                    const vector<int> &inverse) {
    if (slot <= n || refs[slot] != 1 || depth[v] < 2)
      return false;
    auto [a, b, inv] = gates[slot];
    int budget = 5;
    vector<Word> residual(W);
    for (int nx : inverse) {
      if ((nx >> 1) == slot)
        continue;
      if (--budget < 0)
        break;
      int pick = 0, count = 0;
      for (int k = 0; k < W; k++) {
        residual[k] = care[k] & (sig[v][k] ^ (-Word(phase))) & get(nx, k);
        int c = __builtin_popcountll(residual[k]);
        if (c > count) {
          count = c;
          pick = k;
        }
      }
      if (!count)
        continue;
      vector<int> ys;
      for (int u = 1; u < slot; u++) {
        if (!refs[u] || depth[u] + 2 > depth[v])
          continue;
        Word bit = residual[pick] & sig[u][pick];
        if (bit && bit != residual[pick])
          continue;
        int y = 2 * u + (bit == 0);
        bool ok = true;
        for (int k = 0; k < W; k++)
          if (residual[k] & ~get(y, k)) {
            ok = false;
            break;
          }
        if (ok)
          ys.push_back(y);
      }
      shuffle(ys.begin(), ys.end(), rng);
      if (ys.size() > 28)
        ys.resize(28);
      for (size_t j = 0; j < ys.size(); j++)
        for (size_t i = 0; i < j; i++) {
          int y = ys[i], z = ys[j];
          auto drops = [&](int q) {
            int u = q >> 1;
            return u > n && refs[u] == 1 && u != (nx >> 1) && u != (y >> 1) &&
                   u != (z >> 1);
          };
          if (!drops(other) && !drops(a) && !drops(b))
            continue;
          bool valid = true;
          for (int k = 0; k < W; k++) {
            Word value = (get(y, k) & get(z, k)) | ~get(nx, k);
            if ((value ^ sig[v][k] ^ (-Word(phase))) & care[k]) {
              valid = false;
              break;
            }
          }
          if (!valid)
            continue;
          refs[y >> 1]++;
          refs[z >> 1]++;
          refs[nx >> 1]++;
          deref(other >> 1);
          deref(a >> 1);
          deref(b >> 1);
          gates[slot] = {y, z, 0};
          simulate(slot);
          gates[v] = {nx, 2 * slot + 1, 1 ^ phase};
          simulate(v);
          return true;
        }
    }
    return false;
  }
  bool rewritten = false;
  void optimize(int v, bool neutral, bool two) {
    rewritten = false;
    observability(v);
    // Use two words containing the most 0 and 1 requirements as cheap filters.
    int pos = 0, neg = 0, pc = 0, nc = 0;
    for (int k = 0; k < W; k++) {
      int p = __builtin_popcountll(care[k] & sig[v][k]),
          q = __builtin_popcountll(care[k] & ~sig[v][k]);
      if (p > pc) {
        pc = p;
        pos = k;
      }
      if (q > nc) {
        nc = q;
        neg = k;
      }
    }
    if (!pc || !nc) {
      replace(v, pc ? 1 : 0);
      return;
    }
    int a = gates[v].a, b = gates[v].b;
    auto can_drop = [&](int l) { return (l >> 1) > n && refs[l >> 1] == 1; };
    bool pair = neutral || can_drop(a) || can_drop(b);
    array<vector<int>, 2> candidates;
    for (int i = 1; i < v; i++) {
      if (!refs[i] || depth[i] > depth[v])
        continue;
      for (int phase = 0; phase < 2; phase++) {
        int k = phase ? neg : pos;
        Word required = (sig[v][k] ^ (-Word(phase))) & care[k];
        Word part = sig[i][k] & required;
        if (part && part != required)
          continue;
        int x = 2 * i + (part == 0);
        int other = phase ? pos : neg;
        auto mismatch = [&](int j) {
          return (get(x, j) ^ sig[v][j] ^ (-Word(phase))) & care[j];
        };
        bool equal = !mismatch(k) && !mismatch(other);
        if (equal) {
          for (int j = 0; j < W; j++)
            if (mismatch(j)) {
              equal = false;
              break;
            }
          if (equal) {
            replace(v, x ^ phase);
            return;
          }
        }
        if (!pair || depth[i] >= depth[v])
          continue;
        // A and B in an AND replacement must both contain the complete on-set.
        bool covers = true;
        for (int j = 0; j < W; j++) {
          if ((sig[v][j] ^ (-Word(phase))) & care[j] & ~get(x, j)) {
            covers = false;
            break;
          }
        }
        if (covers)
          candidates[phase].push_back(x);
      }
    }
    int saving = -1;
    Gate chosen;
    for (int phase = 0; phase < 2; phase++) {
      int k = phase ? pos : neg;
      auto &xs = candidates[phase];
      if (neutral)
        shuffle(xs.begin(), xs.end(), rng);
      for (size_t i = 0; i < xs.size(); i++) {
        int x = xs[i];
        for (size_t j = 0; j < i; j++) {
          int y = xs[j];
          if ((x == a && y == b) || (x == b && y == a))
            continue;
          auto freed = [&](int z) {
            return can_drop(z) && (z >> 1) != (x >> 1) && (z >> 1) != (y >> 1);
          };
          int gain = int(freed(a)) + int(freed(b));
          if (gain <= saving || (!gain && !neutral))
            continue;
          auto bad = [&](int h) {
            return ((get(x, h) & get(y, h)) ^ sig[v][h] ^ (-Word(phase))) &
                   care[h];
          };
          if (bad(k))
            continue;
          bool valid = true;
          for (int h = 0; h < W; h++)
            if (bad(h)) {
              valid = false;
              break;
            }
          if (valid) {
            chosen = {x, y, phase};
            saving = gain;
          }
        }
      }
    }
    if (two && saving < 1 && pair) {
      for (int phase = 0; phase < 2; phase++) {
        const auto &inverse = candidates[1 - phase];
        if (rewrite_pair(v, a >> 1, b, phase, inverse) ||
            rewrite_pair(v, b >> 1, a, phase, inverse)) {
          rewritten = true;
          return;
        }
      }
    }
    if (saving >= 0) {
      refs[chosen.a >> 1]++;
      refs[chosen.b >> 1]++;
      deref(a >> 1);
      deref(b >> 1);
      gates[v] = chosen;
      simulate(v);
    }
  }
  int run(int seed) {
    int m, o;
    if (!(cin >> n >> m >> o) || n < 1 || n > 16 || m < 0 || o < 1)
      return 1;
    rng.seed(seed);
    N = n + m + 1;
    W = max(1, (1 << n) / 64);
    gates.resize(N);
    alias.assign(N, -1);
    refs.resize(N);
    depth.resize(N);
    changed.resize(N);
    out.resize(o);
    care.resize(W);
    sig.assign(N, vector<Word>(W));
    flipped = sig;
    for (int i = 1; i <= n; i++)
      for (int j = 0; j < 64 * W; j++)
        sig[i][j / 64] |= Word((j >> (i - 1)) & 1) << (j % 64);
    for (int i = n + 1; i < N; i++) {
      int a, b;
      if (!(cin >> a >> b) || a < 0 || b < 0 || a >= 2 * i || b >= 2 * i)
        return 2;
      gates[i] = {a, b, 0};
      refs[a >> 1]++;
      refs[b >> 1]++;
      simulate(i);
    }
    for (int &x : out) {
      if (!(cin >> x) || x < 0 || x >= 2 * N)
        return 3;
      refs[x >> 1]++;
    }
    // Reverse traversal keeps all donor functions and depths unchanged.
    // Only the flipped current fanout cone is needed; its on-care outputs
    // still equal the original outputs. Recompute downstream values on edits.
    for (int i = N - 1; i > n; i--)
      if (refs[i]) {
        auto before = gates[i];
        optimize(i, seed != 0, seed < 0);
        if (!rewritten && alias[i] < 0 && gates[i].a == before.a &&
            gates[i].b == before.b && gates[i].inv == before.inv)
          continue;
        for (int j = i + 1; j < N; j++)
          if (refs[j] && changed[j])
            simulate(j);
      }
    for (int i = n + 1; i < N; i++)
      cout << gates[i].a << " " << gates[i].b << " " << gates[i].inv << "\n";
    for (int x : out)
      cout << x << " ";
    cout << "\n";
    return 0;
  }
};
int main(int argc, char **argv) {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  return Network().run(argc > 1 ? stoi(argv[1]) : 0);
}
