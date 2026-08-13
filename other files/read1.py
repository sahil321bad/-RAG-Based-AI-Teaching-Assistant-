import requests
import os
import json
import pandas as pd

def create_embedding(text_list):
    r  = requests.post("http://localhost:11434/api/embed", json={
        'model':'bge-m3',
        'input':text_list
    })
    

    data = r.json()

    if "embeddings" not in data:
        print("\nEmbedding request failed!")
        print("Response:", data)
        return None
    return data["embeddings"]




jsons = os.listdir('jsons')
my_dicts = []
chunk_id = 0

for json_file in jsons:
    with open(f'jsons/{json_file}',"r", encoding="utf-8") as f :
        content = json.load(f)
        print(f'creating embedding of {json_file}')
        
        embeddings = create_embedding([c['text'] for c in content['chunks']])
        
        
        if embeddings is None:
            print(f"Skipping {json_file}")
            continue
        
        
        for i,chunk in enumerate (content['chunks']):
            chunk['chunk_id'] = chunk_id
            chunk['embedding'] = embeddings[i]
            chunk_id +=1
            my_dicts.append(chunk)

df = pd.DataFrame.from_records(my_dicts)
print(df)

