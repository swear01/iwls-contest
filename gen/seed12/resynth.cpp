// Exact resubstitution across the complete live graph, with required times.
// Streams use AND-gate literals (var * 2 + negative phase).
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Word = uint64_t;
struct Gate {
  int a = 0, b = 0;
};
struct Graph {
  int n, N, W, cap, slack = 0;
  vector<int> out, depth, refs, order, req, mark, free_nodes;
  vector<Gate> nodes;
  vector<vector<Word>> tt, alt;
  vector<Word> care;
  vector<int> active;
  int passes = 1;
  bool neighbors = false;
  bool cuts = false, skew = false;
  bool salvage = false, xor_lookup = false, explore = false;
  bool bounded = false, wide = false;
  mt19937 rnd;

  Word bit(int l, int k) const { return tt[l / 2][k] ^ (-Word(l & 1)); }
  Word flip(int l, int k) const {
    return (mark[l / 2] ? alt[l / 2][k] : tt[l / 2][k]) ^ (-Word(l & 1));
  }
  void eval(int i) {
    auto [a, b] = nodes[i];
    depth[i] = 1 + max(depth[a / 2], depth[b / 2]);
    for (int k = 0; k < W; k++)
      tt[i][k] = bit(a, k) & bit(b, k);
  }
  void visit(int v) {
    if (mark[v] == 1)
      throw logic_error("cycle");
    if (refs[v]++ || v <= n)
      return;
    mark[v] = 1;
    visit(nodes[v].a / 2);
    visit(nodes[v].b / 2);
    mark[v] = 2;
    order.push_back(v);
  }
  // Rebuild the order after grafting a signal that may have been numbered
  // later.
  void update(bool init = false) {
    vector<int> dirty = mark;
    if (!init)
      for (int j : free_nodes)
        dirty[j] = 1;
    order.clear();
    fill(refs.begin(), refs.end(), 0);
    fill(mark.begin(), mark.end(), 0);
    for (int x : out)
      visit(x / 2);
    fill(mark.begin(), mark.end(), 0);
    for (int i : order)
      if (init || dirty[i])
        eval(i);
    int d = 0;
    for (int x : out)
      d = max(d, depth[x / 2]);
    if (init)
      cap = d + slack;
    if (d > cap)
      throw logic_error("output exceeds depth");
    fill(req.begin(), req.end(), cap);
    for (auto it = order.rbegin(); it != order.rend(); ++it) {
      int i = *it;
      for (int x : {nodes[i].a, nodes[i].b})
        req[x / 2] = min(req[x / 2], req[i] - 1);
    }
  }
  void observe(int v) {
    fill(mark.begin(), mark.end(), 0);
    mark[v] = 1;
    for (int k = 0; k < W; k++)
      alt[v][k] = ~tt[v][k];
    for (int i : order) {
      auto [a, b] = nodes[i];
      if (!mark[a / 2] && !mark[b / 2])
        continue;
      mark[i] = 1;
      for (int k = 0; k < W; k++)
        alt[i][k] = flip(a, k) & flip(b, k);
    }
    fill(care.begin(), care.end(), 0);
    for (int x : out)
      if (mark[x / 2])
        for (int k = 0; k < W; k++)
          care[k] |= tt[x / 2][k] ^ alt[x / 2][k];
  }
  void drop(int i) {
    if (--refs[i] || i <= n)
      return;
    free_nodes.push_back(i);
    drop(nodes[i].a / 2);
    drop(nodes[i].b / 2);
  }
  void undo() {
    for (int i : free_nodes) {
      refs[nodes[i].a / 2]++;
      refs[nodes[i].b / 2]++;
    }
  }
  void redirect(int v, int lit) {
    for (int i : order)
      if (i != v && mark[i]) {
        auto &g = nodes[i];
        if (g.a / 2 == v)
          g.a = lit ^ (g.a & 1);
        if (g.b / 2 == v)
          g.b = lit ^ (g.b & 1);
      }
    for (int &x : out)
      if (x / 2 == v)
        x = lit ^ (x & 1);
  }
  // If the on-set for the chosen phase is contained in a literal, it is
  // eligible as an AND input. Use one discriminating word before the full scan.
  int covers(int i, int k, int v, int p, int mask = 1) const {
    Word need = care[k] & (tt[v][k] ^ (-Word(p))) & bit(mask, k);
    Word s = need & tt[i][k];
    if (s && s != need)
      return -1;
    int x = i * 2 + !s;
    for (int j : active)
      if (care[j] & (tt[v][j] ^ (-Word(p))) & bit(mask, j) & ~bit(x, j))
        return -1;
    return x;
  }
  int pivot(int v, int p, int gate = 1) const {
    int best = 0, index = -1;
    for (int k = 0; k < W; k++) {
      int pop = __builtin_popcountll(care[k] & (tt[v][k] ^ (-Word(p))) &
                                     bit(gate, k));
      if (pop > best) {
        best = pop;
        index = k;
        if (pop == 64)
          break;
      }
    }
    return index;
  }
  bool exact(int v, int p, int k, int x, int y = 1, int mask = 1) const {
    auto fails = [&](int j) {
      return ((bit(x, j) & bit(y, j)) ^ tt[v][j] ^ (-Word(p))) & care[j] &
             bit(mask, j);
    };
    if (fails(k))
      return false;
    for (int j : active)
      if (fails(j))
        return false;
    return true;
  }
  // Find (a & b) | (c & d) on the observable minterms. For each
  // variable pair, discard polarities that touch the off-set. Index
  // the remaining products by whether they cover one required minterm.
  bool products(int v, int p, int on, int off, const vector<int> &avail) {
    Word witness = care[on] & (tt[v][on] ^ -Word(p));
    witness &= -witness;
    array<vector<Gate>, 2> parts;
    auto forbidden = [&](int k, int a, int b) {
      return bit(a, k) & bit(b, k) & care[k] & (tt[v][k] ^ -Word(!p));
    };
    for (size_t i = 1; i < avail.size(); i++)
      for (size_t j = 0; j < i; j++)
        for (int polarity = 0; polarity < 4; polarity++) {
          int a = avail[i] * 2 + (polarity & 1);
          int b = avail[j] * 2 + (polarity >> 1);
          if (forbidden(off, a, b))
            continue;
          int cls = !!(witness & bit(a, on) & bit(b, on));
          if (parts[cls].size() >= 80 ||
              none_of(active.begin(), active.end(),
                      [&](int k) { return bit(a, k) & bit(b, k) & care[k]; }) ||
              any_of(active.begin(), active.end(),
                     [&](int k) { return forbidden(k, a, b); }))
            continue;
          parts[cls].push_back({a, b});
        }
    for (auto g : parts[1])
      for (auto &side : parts)
        for (auto h : side) {
          auto misses = [&](int k) {
            return care[k] & (tt[v][k] ^ -Word(p)) &
                   ~(bit(g.a, k) & bit(g.b, k)) & ~(bit(h.a, k) & bit(h.b, k));
          };
          if (misses(on) || any_of(active.begin(), active.end(), misses))
            continue;
          int x = free_nodes[1], y = free_nodes[2];
          nodes[x] = g;
          nodes[y] = h;
          nodes[v] = {2 * x + 1, 2 * y + 1};
          redirect(v, 2 * v + (p ^ 1));
          return true;
        }
    return false;
  }
  // Recover a wire in the old cone. If the root is replaced by one AND
  // then any immediate child left unreferenced pays for a strict gain.
  bool recover(int v, bool neutral, int *on,
               const array<vector<int>, 2> &pool) {
    if (free_nodes.size() < 2)
      return false;
    auto pays = [&](int x, int y) {
      if (neutral)
        return true;
      vector<int> pinned;
      auto pin = [&](auto &&self, int i) -> void {
        if (i <= n || refs[i] ||
            find(pinned.begin(), pinned.end(), i) != pinned.end())
          return;
        pinned.push_back(i);
        self(self, nodes[i].a / 2);
        self(self, nodes[i].b / 2);
      };
      pin(pin, x / 2);
      pin(pin, y / 2);
      return pinned.size() + 1 < free_nodes.size();
    };
    for (int p = 0; p < 2; ++p) {
      auto candidates = pool[p];
      for (int i : free_nodes) {
        if (i == v || depth[i] > req[v])
          continue;
        int x = covers(i, on[p], v, p);
        if (x < 0)
          continue;
        if (exact(v, p, on[1 - p], x)) {
          redirect(v, x ^ p);
          return true;
        }
        if (depth[i] == req[v])
          continue;
        for (int y : candidates) {
          if (min(x, y) == min(nodes[v].a, nodes[v].b) &&
              max(x, y) == max(nodes[v].a, nodes[v].b))
            continue;
          if (!exact(v, p, on[1 - p], x, y) || !pays(x, y))
            continue;
          nodes[v] = {x, y};
          redirect(v, 2 * v + p);
          return true;
        }
        candidates.push_back(x);
      }
    }
    return false;
  }

  // Project the care set to two informative words. XOR distributes
  // over this projection. Check every candidate on the full care set.
  bool parity(int v, int *on, const vector<int> &avail) {
    int k = on[0], l = on[1];
    auto sig = [&](int i) {
      Word x = tt[i][k] & care[k], y = tt[i][l] & care[l];
      return x ^ ((y << 29) | (y >> 35));
    };
    Word x = care[l];
    Word inv = care[k] ^ ((x << 29) | (x >> 35));
    Word goal = sig(v);
    unordered_multimap<Word, int> index;
    index.reserve(avail.size());
    for (int i : avail) {
      Word s = sig(i);
      for (int p = 0; p < 2; ++p) {
        auto range = index.equal_range(s ^ goal ^ (p ? inv : 0));
        for (auto it = range.first; it != range.second; ++it) {
          int j = it->second;
          if (any_of(active.begin(), active.end(), [&](int m) {
                return (tt[i][m] ^ tt[j][m] ^ tt[v][m] ^ -Word(p)) & care[m];
              }))
            continue;
          int a = free_nodes[1], b = free_nodes[2];
          nodes[a] = {2 * i, 2 * j};
          nodes[b] = {2 * i + 1, 2 * j + 1};
          nodes[v] = {2 * a + 1, 2 * b + 1};
          redirect(v, 2 * v + p);
          return true;
        }
      }
      index.emplace(s, i);
    }
    return false;
  }

  // A prefix of free_nodes is closed under fanout up to v. Every
  // excluded fanin stays available as an input to the replacement.
  bool projected_cut(int v, int count, bool neutral) {
    vector<int> leaves;
    auto end = free_nodes.begin() + count;
    for (int k = 0; k < count; ++k) {
      auto g = nodes[free_nodes[k]];
      for (int i : {g.a / 2, g.b / 2}) {
        if (find(free_nodes.begin(), end, i) != end ||
            find(leaves.begin(), leaves.end(), i) != leaves.end())
          continue;
        leaves.push_back(i);
        if (leaves.size() > 5)
          return false;
      }
    }
    int m = leaves.size();
    if (m < 2)
      return false;
    using Bits = uint32_t;
    const int width = 1 << m;
    const Bits full = width == 32 ? ~Bits(0) : (Bits(1) << width) - 1;
    Bits seen = 0, ones = 0;
    for (int w : active) {
      auto partition = [&](auto &&self, int j, int tag, Word set) -> void {
        if (!set)
          return;
        if (j == m) {
          Bits mask = Bits(1) << tag;
          seen |= mask;
          if (tt[v][w] & set)
            ones |= mask;
          return;
        }
        Word t = tt[leaves[j]][w];
        self(self, j + 1, tag, set & ~t);
        self(self, j + 1, tag | (1 << j), set & t);
      };
      partition(partition, 0, 0, care[w]);
      if (seen == full)
        break;
    }
    // Both values of an essential leaf occur in a pair of cared rows.
    static constexpr Bits pattern[] = {0xaaaaaaaa, 0xcccccccc, 0xf0f0f0f0,
                                       0xff00ff00, 0xffff0000};
    int essential = 0;
    for (int j = 0; j < m; ++j) {
      int step = 1 << j;
      if (seen & (seen << step) & pattern[j] & (ones ^ (ones << step)))
        ++essential;
    }
    int budget = min(5, count - !neutral);
    if (!neighbors && essential > budget + 1)
      return false;
    struct Term {
      Bits bits;
      int level, a, b;
    };
    vector<Term> ts;
    vector<int> group[4];
    // Terms come in polarity pairs. For an identical projected truth
    // keep the earliest arrival at each construction cost.
    auto add = [&](int cost, Bits bits, int level, int a, int b) {
      int i = ts.size();
      ts.push_back({bits, level, a, b});
      ts.push_back({bits ^ seen, level, a, b});
      group[cost].push_back(i);
      group[cost].push_back(i + 1);
    };
    for (int i = 0; i < m; ++i)
      add(0, pattern[i] & seen, depth[leaves[i]], 2 * leaves[i], -1);
    // Live gates computed solely from boundary signals are free inputs.
    // The new literal may be useful even when its original cone was elsewhere.
    if (neighbors) {
      for (int i : order) {
        if (ts.size() >= size_t(2 * (m + 2)))
          break;
        if (!refs[i] || mark[i] || depth[i] >= req[v])
          continue;
        auto [a, b] = nodes[i];
        auto value = [&](int x) -> int {
          for (size_t j = 0; j < ts.size(); j += 2)
            if (ts[j].a / 2 == x / 2)
              return int(j) + (x & 1);
          return -1;
        };
        int u = value(a);
        if (u < 0)
          continue;
        int w = value(b);
        if (w < 0)
          continue;
        Bits result = ts[u].bits & ts[w].bits;
        if (!result || result == seen)
          continue;
        if (any_of(ts.begin(), ts.end(),
                   [&](const Term &t) { return t.bits == result; }))
          continue;
        add(0, result, depth[i], 2 * i, -1);
      }
    }
    if (essential > budget + 1 && ts.size() == size_t(2 * m))
      return false;
    int used = 0;
    auto emit = [&](auto &&self, int idx) -> int {
      auto t = ts[idx];
      if (t.b < 0)
        return t.a ^ (idx & 1);
      int a = self(self, t.a), b = self(self, t.b);
      int gate = free_nodes[++used];
      nodes[gate] = {a, b};
      return 2 * gate + (idx & 1);
    };
    // A late literal can meet a three-gate subtree in the last level.
    // Only build these extra terms when a zero-cost final input covers
    // the target in at least one polarity.
    bool asymmetric =
        skew && budget >= 4 &&
        any_of(group[0].begin(), group[0].end(), [&](int i) {
          Bits b = ts[i].bits;
          return (b & ones) == ones || (b & (seen ^ ones)) == (seen ^ ones);
        });
    for (int area = 1; area <= budget; ++area) {
      unordered_map<Bits, int> uniq;
      for (int left = 0; left <= 2; ++left) {
        int right = area - left - 1;
        if (right < left || (right > 2 && !(asymmetric && !left && right == 3)))
          continue;
        for (int x : group[left]) {
          auto a = ts[x];
          if (a.level >= req[v])
            continue;
          bool plus = (a.bits & ones) == ones;
          bool minus = (a.bits & (seen ^ ones)) == (seen ^ ones);
          if (area > 2 && !(asymmetric && area == 3) && !plus && !minus)
            continue;
          for (int y : group[right]) {
            if (left == right && y >= x)
              break;
            auto b = ts[y];
            int level = 1 + max(a.level, b.level);
            if (level > req[v])
              continue;
            Bits bits = a.bits & b.bits;
            if (bits == ones || bits == (seen ^ ones)) {
              int u = emit(emit, x), w = emit(emit, y);
              nodes[v] = {u, w};
              redirect(v, 2 * v + (bits != ones));
              return true;
            }
            if (area > (asymmetric ? 3 : 2) || area >= budget ||
                level >= req[v] || !bits || bits == a.bits || bits == b.bits)
              continue;
            Bits key = min(bits, bits ^ seen);
            auto it = uniq.find(key);
            if (it != uniq.end() && it->second <= level)
              continue;
            uniq[key] = level;
            add(area, bits, level, x, y);
          }
        }
      }
    }
    return false;
  }

  bool attempt(int v, bool neutral) {
    free_nodes.clear();
    observe(v);
    active.clear();
    for (int j = 0; j < W; j++)
      if (care[j])
        active.push_back(j);
    if (active.size() > 4) {
      swap(active[1], active[active.size() - 1]);
      swap(active[2], active[active.size() / 2]);
    }
    vector<int> avail;
    array<vector<int>, 2> pool;
    int on[2] = {pivot(v, 0), pivot(v, 1)};
    if (on[0] < 0 || on[1] < 0) {
      redirect(v, on[0] < 0 ? 0 : 1);
      return true;
    }
    free_nodes.clear();
    free_nodes.push_back(v);
    drop(nodes[v].a / 2);
    drop(nodes[v].b / 2);
    // Exclude every fanout, and every node paid for by the freed cone.
    for (int i = 1; i < N; i++) {
      if (mark[i] || (i > n && !refs[i]) || depth[i] > req[v])
        continue;
      if (depth[i] + 2 <= req[v])
        avail.push_back(i);
      for (int p = 0; p < 2; p++) {
        int x = covers(i, on[p], v, p);
        if (x < 0)
          continue;
        if (exact(v, p, on[1 - p], x)) {
          redirect(v, x ^ p);
          return true;
        }
        if (depth[i] < req[v])
          pool[p].push_back(x);
      }
    }
    int budget = int(free_nodes.size()) - !neutral;
    if (budget <= 0) {
      undo();
      return false;
    }
    for (int p = 0; p < 2; p++) {
      auto &lits = pool[p];
      shuffle(lits.begin(), lits.end(), rnd);
      if (bounded && lits.size() > 36)
        lits.resize(36);
      for (size_t j = 1; j < lits.size(); j++)
        for (size_t i = 0; i < j; i++) {
          int x = lits[i], y = lits[j];
          if ((min(x, y) == min(nodes[v].a, nodes[v].b)) &&
              (max(x, y) == max(nodes[v].a, nodes[v].b)))
            continue;
          if (exact(v, p, on[1 - p], x, y)) {
            nodes[v] = {x, y};
            redirect(v, 2 * v + p);
            return true;
          }
        }
    }
    if (salvage && recover(v, neutral, on, pool))
      return true;
    if (xor_lookup && budget >= 3 && parity(v, on, avail))
      return true;
    if (cuts && budget >= 2) {
      // At most two cuts per root. Deeper cuts can exploit more don't-cares.
      int count = min(7, int(free_nodes.size()));
      if (projected_cut(v, count, neutral))
        return true;
      if (count > 3 && projected_cut(v, 3 + (count - 4) / 2, neutral))
        return true;
    }
    // F = ~mask | (x & y). Prune by residual on-set. The inverse
    // literal is itself sufficient on its branch of the decomposition.
    if (budget >= 2) {
      for (int p = 0; p < 2; p++) {
        int tries = 0;
        for (int mask : pool[1 - p]) {
          if (++tries > (bounded ? 3 : 8))
            break;
          int k = pivot(v, p, mask);
          if (k < 0)
            continue;
          vector<int> ys;
          for (int i : avail) {
            int x = covers(i, k, v, p, mask);
            if (x >= 0)
              ys.push_back(x);
          }
          shuffle(ys.begin(), ys.end(), rnd);
          if (ys.size() > 48)
            ys.resize(48);
          for (size_t j = 1; j < ys.size(); j++)
            for (size_t i = 0; i < j; i++) {
              if (exact(v, p, on[1 - p], ys[i], ys[j], mask)) {
                int a = free_nodes[1];
                nodes[a] = {ys[i], ys[j]};
                nodes[v] = {mask, 2 * a + 1};
                redirect(v, 2 * v + (p ^ 1));
                return true;
              }
            }
        }
      }
    }
    // Two products cover complementary parts of the care set. Build a
    // Shannon selector only when both data cofactors match a single wire.
    if (budget >= 3 && !avail.empty()) {
      shuffle(avail.begin(), avail.end(), rnd);
      int tries = 0;
      for (int i : avail) {
        if (++tries > (bounded ? 4 : 18))
          break;
        int inputs[2] = {-1, -1};
        for (int p = 0; p < 2; p++) {
          int mask = 2 * i + p;
          int k = pivot(v, 0, mask);
          if (k < 0) {
            inputs[p] = 0;
            continue;
          }
          int l = pivot(v, 1, mask);
          if (l < 0) {
            inputs[p] = 1;
            continue;
          }
          for (int j : avail) {
            Word goal = tt[v][k] & care[k] & bit(mask, k);
            int x = 2 * j + !(goal & tt[j][k]);
            if (exact(v, 0, l, x, 1, mask)) {
              inputs[p] = x;
              break;
            }
          }
          if (inputs[p] < 0)
            break;
        }
        if (inputs[1] >= 0) {
          int x = free_nodes[1], y = free_nodes[2];
          nodes[x] = {i * 2, inputs[0]};
          nodes[y] = {i * 2 + 1, inputs[1]};
          nodes[v] = {2 * x + 1, 2 * y + 1};
          redirect(v, 2 * v + 1);
          return true;
        }
      }
    }
    if (wide && budget >= 3 && avail.size() >= 2) {
      // Give the boundary of the old cone priority over unrelated wires.
      vector<int> sample;
      for (int gate : free_nodes)
        for (int x : {nodes[gate].a, nodes[gate].b}) {
          int i = x / 2;
          if (i && refs[i] && depth[i] + 2 <= req[v] &&
              find(sample.begin(), sample.end(), i) == sample.end())
            sample.push_back(i);
        }
      for (int i : avail) {
        if (sample.size() >= 16)
          break;
        if (find(sample.begin(), sample.end(), i) == sample.end())
          sample.push_back(i);
      }
      for (int p = 0; p < 2; p++)
        if (products(v, p, on[p], on[1 - p], sample))
          return true;
    }
    undo();
    return false;
  }
  int run(int seed, bool fast) {
    bounded = fast;
    int m, o;
    if (!(cin >> n >> m >> o) || n < 1 || n > 16 || m < 0 || o < 1)
      return 1;
    W = max(1, (1 << n) / 64);
    N = n + 1 + m;
    nodes.resize(N);
    tt.assign(N, vector<Word>(W));
    alt = tt;
    care.resize(W);
    refs.resize(N);
    out.resize(o);
    depth.resize(N);
    req.resize(N);
    mark.resize(N);
    rnd.seed(seed);
    for (int i = 1; i <= n; i++)
      for (int j = 0; j < 64 * W; j++)
        tt[i][j / 64] |= Word((j >> (i - 1)) & 1) << (j % 64);
    for (int i = n + 1; i < N; i++) {
      auto &g = nodes[i];
      if (!(cin >> g.a >> g.b) || g.a < 0 || g.b < 0 || g.a >= 2 * i ||
          g.b >= 2 * i)
        return 2;
    }
    for (int &x : out)
      if (!(cin >> x) || x < 0 || x >= 2 * N)
        return 3;
    update(true);
    for (int pass = 0; pass < passes; ++pass) {
      auto work = order;
      reverse(work.begin(), work.end());
      if (seed)
        shuffle(work.begin(), work.end(), rnd);
      for (int i : work) {
        if (!refs[i])
          continue;
        // A zero-gain step occasionally exposes a new replacement on a later
        // pass.
        bool neutral = seed && rnd() % (explore ? 2 : 9) == 0;
        if (attempt(i, neutral))
          update();
      }
    }
    vector<int> ids(N);
    iota(ids.begin(), ids.end(), 0);
    auto lit = [&](int x) { return 2 * ids[x / 2] + (x & 1); };
    int index = n;
    for (int i : order) {
      cout << lit(nodes[i].a) << " " << lit(nodes[i].b) << " 0\n";
      ids[i] = ++index;
    }
    // Preserve the round-eleven protocol. Unused gates are discarded by
    // AIG.write.
    for (int i = index + 1; i < N; i++)
      cout << "0 0 0\n";
    for (int x : out)
      cout << lit(x) << " ";
    cout << "\n";
    return 0;
  }
};
int main(int argc, char **argv) {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  Graph graph;
  bool bounded = false;
  for (int i = 2; i < argc; ++i) {
    if (string(argv[i]) == "--bounded")
      bounded = true;
    else if (string(argv[i]) == "--products")
      graph.wide = true;
    else if (string(argv[i]) == "--recover")
      graph.salvage = true;
    else if (string(argv[i]) == "--explore")
      graph.explore = true;
    else if (string(argv[i]) == "--skew")
      graph.skew = graph.cuts = true;
    else if (string(argv[i]) == "--neighbors")
      graph.neighbors = graph.cuts = true;
    else if (string(argv[i]) == "--passes" && i + 1 < argc) {
      graph.passes = stoi(argv[++i]);
      if (graph.passes < 1 || graph.passes > 100)
        return 4;
    } else if (string(argv[i]) == "--cuts")
      graph.cuts = true;
    else if (string(argv[i]) == "--xor")
      graph.xor_lookup = true;
    else if (string(argv[i]) == "--slack" && i + 1 < argc) {
      graph.slack = stoi(argv[++i]);
      if (graph.slack < 0 || graph.slack > 999)
        return 4;
    } else
      return 4;
  }
  return graph.run(argc > 1 ? stoi(argv[1]) : 0, bounded);
}
