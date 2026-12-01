
graph = {
    'A': ['B', 'C'],
    'B': ['C'],
    'C': ['A']
}

# Initialize PageRank
pages = graph.keys()
n = len(pages)
rank = {page: 1/n for page in pages}

d = 0.85
iterations = 10

for _ in range(iterations):
    new_rank = {}

    for page in pages:
        score = (1-d)/n

        for p in pages:
            if page in graph[p]:
                score += d * rank[p] / len(graph[p])

        new_rank[page] = score

    rank = new_rank

print("PageRank Scores:")
for page, score in rank.items():
    print(page, ":", round(score, 4))
