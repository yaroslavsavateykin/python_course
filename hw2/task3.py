"""
3*. Алгоритм k-means
На вход алгоритму подается:
а) Число N - размерность векторов
б) Число K - количество векторов
г) Число C < K - число центроидов
д) Далее в N*K строках – вектора (по 1ой компоненте на строку)

Необходимо реализовать алгоритм кластеризации k-means, т.е. вывести K чисел от 1 до C – номер кластера, к которому относится K-ый вектор.

В качестве начального приближения возьмите первые C векторов.

https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_k-%D1%81%D1%80%D0%B5%D0%B4%D0%BD%D0%B8%D1%85
"""

# N = 2
# K = 10
# C = 3


def distance(a, b):
    return (sum((a[i] - b[i]) ** 2 for i in range(len(a)))) ** 0.5


def main():
    N = int(input("размерность векторов:\t"))
    K = int(input("количество векторов:\t"))
    C = int(input("число центроидов:\t"))

    def mean(vectors: list[list[float]]) -> list[float]:
        m = [0.0] * N
        for v in vectors:
            for i in range(N):
                m[i] += v[i]
        for i in range(N):
            m[i] /= len(vectors)
        return m

    all_comp = []
    for _ in range(N * K):
        all_comp.append(float(input()))

    all_vec = []
    for k in range(K):
        all_vec.append(all_comp[k * N : (k + 1) * N])

    centroids = all_vec[:C]
    clusters = [-1] * K

    while True:
        changed = False

        for i, v in enumerate(all_vec):
            d = [distance(v, c) for c in centroids]
            new_cluster = d.index(min(d))

            if new_cluster != clusters[i]:
                clusters[i] = new_cluster
                changed = True

        if not changed:
            break

        for c in range(C):
            cluster = [all_vec[i] for i in range(K) if clusters[i] == c]

            if cluster:
                centroids[c] = mean(cluster)

    for cl in clusters:
        print(cl + 1)


if __name__ == "__main__":
    main()
