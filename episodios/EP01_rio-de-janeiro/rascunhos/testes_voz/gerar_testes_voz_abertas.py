import subprocess, soundfile as sf, os, json
from kokoro_onnx import Kokoro
OUT='/tmp/claude-0/out'; P='/tmp/claude-0/piper'
falas={
'rafa':["Partiu, Dudu!","Segura firme que eu conheço um atalho.","Nova região desbloqueada! Bora explorar?"],
'luana':["Eu acho o caminho lá de cima!","Caraca, tá lá! Mas tá fechando!","Ninguém derruba esse mate!","Olha isso! Ninguém me falou desse lugar.","Nova região desbloqueada! Bora explorar?"],
'dudu':["Pôr do sol sem mate com biscoito? Não dá.","Valeu, parceiro!","Deixa comigo, já combinei tudo com o pessoal da barraca.","Nova região desbloqueada! Bora explorar?"],
'ambulante':["Meu parceiro em São Conrado ainda tem!"]}
# (personagem, rotulo_voz, motor, modelo, velocidade)  piper: length_scale (>1 = mais lento); kokoro: speed
elenco=[('rafa','cadu','piper','pt_BR-cadu-medium',1.12),
        ('rafa','alex','kokoro','pm_alex',0.92),
        ('luana','dora','kokoro','pf_dora',1.12),
        ('luana','dora-calma','kokoro','pf_dora',0.98),
        ('dudu','jeff','piper','pt_BR-jeff-medium',0.97),
        ('dudu','santa','kokoro','pm_santa',1.12),
        ('ambulante','faber','piper','pt_BR-faber-medium',1.0),
        ('ambulante','edresson','piper','pt_BR-edresson-low',1.0)]
k=Kokoro('/tmp/claude-0/kokoro/model.onnx','/tmp/claude-0/kokoro/voices.bin')
log=[]
for per,rot,motor,mod,vel in elenco:
    for i,t in enumerate(falas[per],1):
        f=f'{OUT}/teste_voz_{per}_{rot}_{i}.wav'
        if motor=='piper':
            subprocess.run(['python3','-m','piper','-m',f'{P}/{mod}.onnx','-f',f,'--length-scale',str(vel)],input=t.encode(),check=True,capture_output=True)
        else:
            a,sr=k.create(t,voice=mod,speed=vel,lang='pt-br'); sf.write(f,a,sr,subtype='PCM_16')
        log.append((os.path.basename(f),t))
json.dump(log,open(f'{OUT}/_lista.json','w'),ensure_ascii=False,indent=0)
print(len(log))
