#include <algorithm>
#include <functional>
#include <iostream>
#include <limits>
#include <queue>
#include <utility>
#include <vector>

using namespace std;

struct Legatura {
    int vecin, cost;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    vector<vector<Legatura>> graf(n + 1);
    for (int i = 0; i < m; ++i) {
        int x, y, cost;
        cin >> x >> y >> cost;
        graf[x].push_back({y, cost});
        graf[y].push_back({x, cost});
    }

    const long long INF = numeric_limits<long long>::max() / 4;
    vector<long long> distanta(n + 1, INF);
    vector<int> ordine;
    ordine.reserve(n);
    using Stare = pair<long long, int>;
    priority_queue<Stare, vector<Stare>, greater<Stare>> coada;
    distanta[n] = 0;
    coada.push({0, n});

    while (!coada.empty()) {
        long long distanta_curenta = coada.top().first;
        int nod = coada.top().second;
        coada.pop();
        if (distanta_curenta != distanta[nod]) {
            continue;
        }
        ordine.push_back(nod);
        for (const Legatura& legatura : graf[nod]) {
            int vecin = legatura.vecin;
            long long candidat = distanta_curenta + legatura.cost;
            if (candidat < distanta[vecin]) {
                distanta[vecin] = candidat;
                coada.push({candidat, vecin});
            }
        }
    }

    vector<long long> lungime(n + 1);
    vector<int> urmator(n + 1);
    int start = n;
    for (int nod : ordine) {
        for (const Legatura& legatura : graf[nod]) {
            int vecin = legatura.vecin;
            if (distanta[vecin] < distanta[nod] &&
                lungime[vecin] + legatura.cost > lungime[nod]) {
                lungime[nod] = lungime[vecin] + legatura.cost;
                urmator[nod] = vecin;
            }
        }
        if (lungime[nod] > lungime[start]) {
            start = nod;
        }
    }

    vector<int> drum;
    for (int nod = start; nod != 0; nod = urmator[nod]) {
        drum.push_back(nod);
    }
    cout << lungime[start] << ' ' << drum.size() << '\n';
    for (size_t i = 0; i < drum.size(); ++i) {
        if (i != 0) {
            cout << ' ';
        }
        cout << drum[i];
    }
    cout << '\n';
}
