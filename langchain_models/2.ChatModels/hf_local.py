from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline  #here import pipeline

llm=HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    task='text-generation',
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_tokens=100
    )
)

model=ChatHuggingFace(llm=llm)

result=model.invoke("What is the most loveliest thing in the world?")

print(result.content)

# first the model will get download in our machine..only once

