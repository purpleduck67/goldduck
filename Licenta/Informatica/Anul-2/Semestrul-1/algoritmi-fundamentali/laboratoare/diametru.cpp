#include <iostream>
#include <queue>
#include <utility>
#include <vector>

using namespace std;

// Returnează un nod aflat la distanță maximă și distanța până la el.
pair<int, int> bfs(const vector<vector<int>>& graf, int start) {
    vector<int> distanta(graf.size(), -1);
    queue<int> coada;
    distanta[start] = 0;
    coada.push(start);
    int cel_mai_departe = start;

    while (!coada.empty()) {
        int nod = coada.front();
        coada.pop();

        for (int vecin : graf[nod]) {
            if (distanta[vecin] == -1) {
                distanta[vecin] = distanta[nod] + 1;
                coada.push(vecin);

                if (distanta[vecin] > distanta[cel_mai_departe]) {
                    cel_mai_departe = vecin;
                }
            }
        }
    }

    return {cel_mai_departe, distanta[cel_mai_departe]};
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    // Intrare: n >= 1, urmat de cele n - 1 muchii ale arborelui neponderat.
    int n;
    if (!(cin >> n) || n < 1) {
        return 0;
    }

    vector<vector<int>> graf(n + 1);
    for (int i = 0; i < n - 1; ++i) {
        int x, y;
        cin >> x >> y;
        graf[x].push_back(y);
        graf[y].push_back(x);
    }

    int capat = bfs(graf, 1).first;
    int diametru = bfs(graf, capat).second;
    cout << diametru << '\n';
}
