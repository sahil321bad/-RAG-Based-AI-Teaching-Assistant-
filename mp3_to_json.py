#create chunks
import whisper
import torch
import json
import os

device = "cuda" if torch.cuda.is_available() else "cpu"


model = whisper.load_model("large-v2",device=device)

audios = os.listdir('audios')

for audio in audios:
    if('_' in audio):
    # print(audio)
        number = audio.split('_')[0]
        title = audio.split('_')[1][:-4]
        print(number,title)

        result = model.transcribe(audio = f'audios/{audio}',
                            language='hi',
                            task='translate',
                            word_timestamps=False)
        chunks = []
        for segment in result['segments']:
            chunks.append({'number':number ,'title':title ,'start':segment['start'],'end':segment['end'],'text':segment['text']})
    
        chunks_with_metadata = {'chunks': chunks, 'text':result['text']}
    
        
        with open(f'jsons/{audio}.json','w') as f :
            json.dump(chunks_with_metadata,f) 


