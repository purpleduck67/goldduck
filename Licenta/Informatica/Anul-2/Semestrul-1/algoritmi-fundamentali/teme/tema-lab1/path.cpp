#include <bits/stdc++.h>
using namespace std;

vector<int> graf[52];
bool nod_folosit[52];
int lungime[52];
long long nr_drumuri[52];

int rang(char c) {
    return (c >= 'a' && c <= 'z') ? c - 'a' : 26 + (c - 'A');
}
char litera(int r) {
    return r < 26 ? 'a' + r : 'A' + (r - 26);
}

void dfs(int nod) {
    nod_folosit[nod] = true;

    for (int urmator : graf[nod])
        if (!nod_folosit[urmator])
            dfs(urmator);

    lungime[nod] = 0;
    nr_drumuri[nod] = 1;
    for (int urmator : graf[nod]) {
        int l = 1 + lungime[urmator];
        if (l > lungime[nod]) {
            lungime[nod] = l;
            nr_drumuri[nod] = nr_drumuri[urmator];
        } else if (l == lungime[nod]) {
            nr_drumuri[nod] = nr_drumuri[nod] + nr_drumuri[urmator];
        }
    }
}

int main() {
    ifstream fin("path.in");
    ofstream fout("path.out");

    int n, m;
    long long k;
    fin >> n >> m >> k;
    for (int i = 0; i < m; i++) {
        char c1, c2;
        fin >> c1 >> c2;
        graf[rang(c1)].push_back(rang(c2));
    }
    for (int i = 0; i < 52; i++)
        sort(graf[i].begin(), graf[i].end());

    int lungime_max = 0;
    for (int i = 0; i < 52; i++) {
        if (!nod_folosit[i]) dfs(i);
        lungime_max = max(lungime_max, lungime[i]);
    }

    int curent = -1;
    for (int i = 0; i < 52; i++) {
        if (lungime[i] != lungime_max) continue;
        if (k <= nr_drumuri[i]) { curent = i; break; }
        k -= nr_drumuri[i];
    }
    string rezultat(1, litera(curent));
    while (lungime[curent] > 0) {
        for (int urmator : graf[curent]) {
            if (lungime[urmator] != lungime[curent] - 1) continue;
            if (k <= nr_drumuri[urmator]) { curent = urmator; break; }
            k -= nr_drumuri[urmator];
        }
        rezultat += litera(curent);
    }

    fout << rezultat << "\n";
}