import os
import requests
import json
import joblib
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def create_embedding(text_list):
    # https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"] 
    return embedding

def inference(prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.2",
        "prompt": prompt,
        'stream': False
    })
    response = r.json()
    print(response)
    return response


df = joblib.load('embeddings.joblib')



incoming_query = input('ask a questions: ')
questions_embedding = create_embedding([incoming_query])[0]



similarities = cosine_similarity(np.vstack(df['embedding']), [questions_embedding]).flatten()
# print(similarities)
top_results = 5
# print(similarities.argsort())
max_indx  = similarities.argsort()[::-1][0:top_results]
# print(max_indx)
new_df = df.loc[max_indx]
# print(new_df[['title', 'number', 'text']])


prompt = f'''here are video subtitle chunks containing video title, video number, start time in seconds , end time in second, the text at that:

{new_df[['title', 'number','start','end','text']].to_json(orient='records')}
--------------------------------------------
"{incoming_query}"
user ask this questions related to the video chunks, you have to answer where and how much content  is taught in which video (in which video and at what timestamp) and guide the user to go to that particular video. if user ask unrelated questions, tell him that you can only answer question related to the course
'''

response = inference(prompt)['response']
print(response)


with open('response.text','w') as f:
    f.write(response)


# for index, item in new_df.iterrows():
#     print(index, item['title'], item['number'], item['text'], item['start'], item['end'])