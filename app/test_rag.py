from rag import answer_question

question = "How much referral bonus does Clef offer?"

result = answer_question(question)

print("\nANSWER")
print(result["answer"])

print("\nSOURCES")
for source in result["sources"]:
    print(source)