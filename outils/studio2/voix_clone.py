# voix clonée d'Abdoul (ses propres vocaux) avec Chatterbox multilingue V3 : cbgen.py textes.json dossier exag cfg [graine]
import sys,json,torch,time,soundfile as sf
from pathlib import Path
import chatterbox.mtl_tts as M
from safetensors.torch import load_file as L
torch.set_num_threads(4)
d=Path('cb');ve=M.VoiceEncoder();ve.load_state_dict(L(d/'ve.safetensors'));t=M.T3(M.T3Config.multilingual());s=L(d/'t3_mtl23ls_v3.safetensors');t.load_state_dict(s)
g=M.S3Gen();print(g.load_state_dict(L(d/'s3gen_v3.safetensors'),strict=False))
m=M.ChatterboxMultilingualTTS(t.eval(),g.eval(),ve.eval(),M.MTLTokenizer(str(d/'grapheme_mtl_merged_expanded_v1.json')),'cpu')
T=json.load(open(sys.argv[1]));o=Path(sys.argv[2]);o.mkdir(exist_ok=True);ex,cf=float(sys.argv[3]),float(sys.argv[4]);seed=int(sys.argv[5]) if len(sys.argv)>5 else 1
m.prepare_conditionals('vx/ref.wav',exaggeration=ex)
for k,x in T.items():
    torch.manual_seed(seed);a=time.time();w=m.generate(x,'fr',exaggeration=ex,cfg_weight=cf);sf.write(o/f'{k}.wav',w[0].numpy(),m.sr);print(k,round(w.shape[1]/m.sr,2),'s en',round(time.time()-a),flush=True)
