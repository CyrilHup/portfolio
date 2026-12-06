"""Run the original app's inference and rendering on a disclosed synthetic still.

No camera, clipboard, source-project edits, or FPS benchmark.
"""
from pathlib import Path
import sys
import hashlib
import json
import argparse

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(r'C:\Users\cyril\OneDrive\Documents\01_Etudes\Postech_Echange_Coree\Cours\Deep_learning\Final_project')
TORCH_ENV = Path(r'C:\Users\cyril\OneDrive\Documents\01_Etudes\Double_Diplome_ETS\MGL870_Architecture_Logicielle\Projet_Individuel\.venv\Lib\site-packages')
sys.path.append(str(TORCH_ENV))
sys.path.insert(0, str(SOURCE))
import cv2
import numpy as np
import torch
import mediapipe
import app_v4 as app

torch.manual_seed(0)
torch.set_num_threads(4)
parser = argparse.ArgumentParser()
parser.add_argument('--hands',action='store_true')
parser.add_argument('--input',default='demo-face-input.png')
parser.add_argument('--output',default='expression-demo.png')
parser.add_argument('--frame-width',type=int)
parser.add_argument('--readable-overlays',action='store_true')
args = parser.parse_args()
image_path = ROOT / args.input
checkpoint = SOURCE / 'emotion_model_best.pth'
frame = cv2.imread(str(image_path))
assert frame is not None
if args.frame_width:
    frame=cv2.resize(frame,(args.frame_width,round(frame.shape[0]*args.frame_width/frame.shape[1])))
rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60,60))
assert len(faces) == 1, f'Expected one detected face, got {len(faces)}'
classifier = app.EmotionClassifier(str(checkpoint), torch.device('cpu'))
assert not classifier.model.training
analyzer = app.FacialAnalyzer()
features = analyzer.analyze(rgb)
hand_gesture,hand_data,hand_debug = None,[],{}
if args.hands:
    recognizer = app.HandRecognizer()
    # The original gesture smoothing requires repeated observations to confirm.
    # Repeat the same still three times; this does not simulate a live FPS test.
    for _ in range(3):
        hand_gesture,hand_data,hand_debug = recognizer.detect(rgb)
x,y,w,h = map(int, faces[0])
margin = int(.1 * min(w,h))
y1,y2 = max(0,y-margin), min(frame.shape[0], y+h+margin)
x1,x2 = max(0,x-margin), min(frame.shape[1], x+w+margin)
# Match main_single exactly, including its RGB path and ROI margin.
roi = (rgb if classifier.in_channels == 3 else frame)[y1:y2,x1:x2]
emotion, confidence, probs = classifier.predict(roi)
emoji, description = app.get_emoji(emotion, features, confidence, hand_gesture)
app.draw_info_panel(frame, classifier, 0)
# A still has no FPS: disclose it instead of displaying a fictitious live rate.
cv2.rectangle(frame, (0,17),(620,34),(30,30,30),-1)
cv2.putText(frame,'Single-image demo | AI-generated person | Actual app prediction',
            (10,30),cv2.FONT_HERSHEY_SIMPLEX,.4,(200,200,200),1)
if args.hands and hand_data:
    frame = recognizer.draw(frame,hand_data,show_points=True)
    info = f"Hand: {hand_gesture}" if args.readable_overlays else f"Hands: {hand_debug['hands_detected']} | Conf: {hand_debug['confidence']:.0%}"
    cv2.putText(frame,info,(10,60),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,255,255),1)
    if hand_gesture in app.HAND_GESTURES and not args.readable_overlays:
        frame = app.draw_emoji(frame,app.HAND_GESTURES[hand_gesture][0],(frame.shape[1]-70,40),50)
color = app.EMOTION_COLORS.get(emotion, (128,128,128))
# These positions intentionally reproduce the original app's display code.
cv2.rectangle(frame,(x,y+35),(x+w,y+h+35),color,2)
label = f'{description}: {confidence*100:.0f}%'
(tw,th),_ = cv2.getTextSize(label,cv2.FONT_HERSHEY_SIMPLEX,.55,2)
cv2.rectangle(frame,(x,y+35-22),(x+tw+8,y+35),color,-1)
cv2.putText(frame,label,(x+4,y+35-6),cv2.FONT_HERSHEY_SIMPLEX,.55,(255,255,255),2)
if args.readable_overlays:
    # Same app rendering functions and computed values; a presentation-only
    # layout keeps the combined emoji and score bars off the face and hand.
    frame=app.draw_emoji(frame,emoji,(12,68),40)
    app.draw_bars(frame,probs,classifier.config.emotions,0,125,0)
else:
    frame = app.draw_emoji(frame,emoji,(x-90,y+35),80)
    app.draw_bars(frame,probs,classifier.config.emotions,x,y+35,w)
frame = app.draw_button_bar(frame,{
    'E':('Emotions',True),'F':('Features',False),'H':('Hands',args.hands),
    'P':('Points',args.hands),'Z':('Fullscreen',False),'S':('Copy',False),'Q':('Quit',False)})
out = ROOT / 'dist/assets' / args.output
assert cv2.imwrite(str(out),frame)
evidence = {
    'input': 'AI-generated fictional adult portrait; not a real participant',
    'input_sha256':hashlib.sha256(image_path.read_bytes()).hexdigest(),
    'processed_frame_shape':list(frame.shape),'frame_width_requested':args.frame_width,
    'presentation_overlay_layout':'Repositioned emoji and bars; original app drawing functions' if args.readable_overlays else 'Original main_single positions',
    'checkpoint':checkpoint.name,
    'checkpoint_sha256':hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
    'source':str(SOURCE / 'app_v4.py'),
    'source_sha256':hashlib.sha256((SOURCE/'app_v4.py').read_bytes()).hexdigest(),
    'versions':{'torch':torch.__version__,'numpy':np.__version__,'opencv':cv2.__version__,'mediapipe':mediapipe.__version__},
    'device':'cpu', 'model_eval':not classifier.model.training,
    'channels':classifier.in_channels,'classes':classifier.config.emotions,
    'image_size':classifier.config.img_size,'test_time_augmentation':True,
    'temporal_history_frames':1,'face_box':[x,y,w,h],'roi_shape':list(roi.shape),
    'emotion':emotion,'display_description':description,'emoji':emoji,
    'hands_enabled':args.hands,'hand_gesture':hand_gesture,'hand_debug':hand_debug,
    'hand_observations_of_same_still':3 if args.hands else 0,
    'hand_landmarks':[[[lm.x,lm.y,lm.z] for lm in hd['landmarks'].landmark] for hd in hand_data],
    'adjusted_confidence':float(confidence),'adjusted_probabilities':probs.tolist(),
    'features':{k:(v.item() if isinstance(v,np.generic) else v) for k,v in features.items()},
    'limitations':'One still image, no accuracy or FPS benchmark. Uses original calibration, mapping and display code; header replaces FPS with synthetic-input disclosure.'}
(ROOT/(Path(args.output).stem+'-output.json')).write_text(json.dumps(evidence,ensure_ascii=False,indent=2),encoding='utf-8')
if args.hands:
    recognizer.close()
print(json.dumps({'output':str(out),'emotion':emotion,'description':description,'confidence':float(confidence),'hand':hand_gesture,'hand_debug':hand_debug,'probs':probs.tolist()}))
