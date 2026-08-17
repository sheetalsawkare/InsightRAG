import json
from retrieval import retrieve


MIN_RECALL = 0.85
MIN_HIT_RATE = 0.90
MIN_MRR = 0.90


def evaluate_retrieval(dataset):

    hit_at_5 = 0
    recall_sum = 0
    precision_sum = 0
    mrr_sum = 0

    for sample in dataset:

        expected_docs = set(sample["expected_documents"])

        docs = retrieve(sample["question"], k=5)

        retrieved_docs = [
            doc.metadata["filename"]
            for doc in docs
        ]

        retrieved_set = set(retrieved_docs)

        relevant_found = len(
            expected_docs.intersection(retrieved_set)
        )

        recall_sum += (
            relevant_found / len(expected_docs)
        )

        precision_sum += (
            relevant_found / len(retrieved_docs)
        )

        if relevant_found > 0:
            hit_at_5 += 1

        rr = 0

        for rank, doc_name in enumerate(
            retrieved_docs,
            start=1
        ):
            if doc_name in expected_docs:
                rr = 1 / rank
                break

        mrr_sum += rr

    n = len(dataset)

    recall = recall_sum / n
    precision = precision_sum / n
    hit_rate = hit_at_5 / n
    mrr = mrr_sum / n

    print(f"Recall@5: {recall:.4f}")
    print(f"Precision@5: {precision:.4f}")
    print(f"HitRate@5: {hit_rate:.4f}")
    print(f"MRR: {mrr:.4f}")

    return {
        "recall": recall,
        "precision": precision,
        "hit_rate": hit_rate,
        "mrr": mrr
    }


with open("app/eval_dataset.json") as f:
    dataset = json.load(f)

metrics = evaluate_retrieval(dataset)


if metrics["recall"] < MIN_RECALL:
    raise Exception(
        f"Recall regression detected: {metrics['recall']:.4f}"
    )

if metrics["hit_rate"] < MIN_HIT_RATE:
    raise Exception(
        f"Hit Rate regression detected: {metrics['hit_rate']:.4f}"
    )

if metrics["mrr"] < MIN_MRR:
    raise Exception(
        f"MRR regression detected: {metrics['mrr']:.4f}"
    )

print("\nEvaluation Passed")