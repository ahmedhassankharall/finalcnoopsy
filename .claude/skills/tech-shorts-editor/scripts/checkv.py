# checkv.py ID..: hears the FINISHED video again and compares it with the words planned (words.py of pre) -> prints only the differences
import sys,subprocess,json,difflib,re,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2)
for n in sys.argv[1:]:
    a=re.findall(r'(\S+?)\[(-?[\d.]+)\]',subprocess.run(['python3','words.py',n],cwd='pre',capture_output=True,text=True).stdout)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'v/{n}/voice.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    b=[(w.word.strip(),w.start) for s in m.transcribe(x,language='ur',beam_size=5,word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]
    A=[p[0].strip('۔،?؟.,') for p in a];B=[p[0].strip('۔،?؟.,') for p in b]
    s=difflib.SequenceMatcher(None,A,B,autojunk=False);print(f'== {n}: planned {len(A)} words, heard {len(B)}, same {round(s.ratio()*100)} %')
    for t,i,j,k,l in s.get_opcodes():
        if t!='equal':print('  ',t,a[i][1] if i<len(a) else '-','|',' '.join(A[i:j]),'->',' '.join(B[k:l]))
