import whisper
import torch
import json
device = "cuda" if torch.cuda.is_available() else "cpu"


model = whisper.load_model("large-v2",device=device)



result = model.transcribe(audio = '14_Introduction_to_CSS_10sec.mp3',
                          language='hi',
                          task='translate',
                          word_timestamps=False)

print(result['segments'])
chunks = []
for segment in result['segments']:
    chunks.append({'start':segment['start'],'end':segment['end'],'text':segment['text']})
    
print(chunks)
with open('output.json','w') as f :
    json.dump(chunks,f)    
