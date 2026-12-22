#include <fstream>
#include <utility>
#include <vector>
#include <bits/stdc++.h>
using namespace std;


int nr_orase, nr_drumuri;
vector<pair<int,int>> vecini[10000];
bool vizitat[10000];
bool drum_folosit[30000];
vector<array<int,3>> rezultat;

bool dfs(int oras, int parinte) {
    vizitat[oras] = true;
    vector<int> libere;

    for (auto [vecin, id] : vecini[oras]) {
        if (drum_folosit[id]) continue;
        drum_folosit[id] = true;

        if (!vizitat[vecin]) {
            bool consumat = dfs(vecin, oras);
            if (!consumat) libere.push_back(vecin);
        } else {
            libere.push_back(vecin);
        }
    }

    int k = libere.size();
    for (int i = 0; i + 1 < k; i += 2)
        rezultat.push_back({libere[i], oras, libere[i + 1]});

    if (k % 2 == 1 && parinte != 0) {
        rezultat.push_back({libere[k - 1], oras, parinte});
        return true;
    }
    return false;
}

int main() {
    ifstream fin("drumuri.in");
    ofstream fout("drumuri.out");

    fin >> nr_orase >> nr_drumuri;
    for (int id = 0; id < nr_drumuri; id++) {
        int a, b;
        fin>>a>>b;
        vecini[a].push_back({b, id});
        vecini[b].push_back({a, id});
    }

    if (nr_drumuri % 2 == 1) {
        fout<<0<<"\n";
        return 0;
    }
    dfs(1, 0);
    fout<<1<<"\n";
    for (auto &p : rezultat)
        fout <<p[0]<<" "<<p[1]<<" "<<p[2]<<"\n";
    return 0;
}