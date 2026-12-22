#include <bits/stdc++.h>
using namespace std;

int main() {
    ifstream fin("dmin.in");
    ofstream fout("dmin.out");
    const int MOD = 104659;
    const long double EPS = 1e-12L;
    int n, m;
    fin >> n >> m;
    vector<vector<pair<int, long double>>> g(n + 1);
    for (int i = 0; i < m; i++) {
        int x, y, c;
        fin >> x >> y >> c;
        long double w = logl((long double)c);
        g[x].push_back({y, w});
        g[y].push_back({x, w});
    }
    vector<long double> d(n + 1, 1e18L);
    vector<int> cnt(n + 1, 0);
    vector<char> done(n + 1, 0);
    typedef pair<long double, int> P;
    priority_queue<P, vector<P>, greater<P>> pq;
    d[1] = 0;
    cnt[1] = 1;
    pq.push({0, 1});
    while (!pq.empty()) {
        int u = pq.top().second;
        pq.pop();
        if (done[u]) continue;
        done[u] = 1;
        for (auto &e : g[u]) {
            int v = e.first;
            if (done[v]) continue;
            long double nd = d[u] + e.second;
            if (nd < d[v] - EPS) {
                d[v] = nd;
                cnt[v] = cnt[u];
                pq.push({nd, v});
            } else if (fabsl(nd - d[v]) <= EPS) {
                cnt[v] = (cnt[v] + cnt[u]) % MOD;
            }
        }
    }
    for (int i = 2; i <= n; i++) fout << cnt[i] % MOD << " ";
    fout << "\n";
    return 0;
}