"""Prepare authorized requests without claiming or simulating a transmission."""
import hashlib,json,re
from pathlib import Path
from email.message import EmailMessage
from email.policy import SMTP
R=Path(__file__).resolve().parents[1];out=R/'research/outreach';out.mkdir(exist_ok=True)
if (out/'queue.json').exists():
 previous=json.loads((out/'queue.json').read_text(encoding='utf8'))
 if any(m['status']=='sent' for m in previous['messages']):raise SystemExit('Already sent: do not overwrite or requeue these requests.')
text=(R/'reports/BRAND-VERIFICATION-REQUESTS.md').read_text(encoding='utf8');queue=[]
for brand,to,cc,source,asin in [('Aiper','service@aiper.com',None,'https://aiper.com/us/faq/','B0HF51H3FS'),('Garvee','branding@garvee.com','support@garvee.com','https://www.garvee.com/pages/contact','B0F83L872B')]:
 section=text.split('## '+brand+' 草稿\n',1)[1].split('\n## ',1)[0].strip()
 subject,body=section.split('\n\n',1);subject=subject.removeprefix('Subject: ')
 body=body.replace('Hello '+brand+' team,','Hello '+brand+' team,\n\nPlease route this request to the team responsible for model documentation and media/affiliate asset permissions.')
 body+='\n\nTendwell\nhttps://hellotendwell.com\n'
 msg=EmailMessage(policy=SMTP);msg['To']=to
 if cc:msg['Cc']=cc
 msg['Subject']=subject;msg['X-Unsent']='1';msg.set_content(body)
 file=out/(brand.lower()+'-model-and-media-request.eml');file.write_bytes(msg.as_bytes())
 queue.append({'id':brand.lower()+'-model-media-2026-12-18','brand':brand,'asin':asin,'to':to,'cc':cc,'recipient_verified_at':'2026-12-18','recipient_source':source,'subject':subject,'body':body,'message_file':file.relative_to(R).as_posix(),'message_sha256':hashlib.sha256(file.read_bytes()).hexdigest(),'status':'blocked_missing_sender_connection','sender':None,'provider_message_id':None,'sent_at':None,'authorization':'User explicitly requested sending the Aiper and Garvee model verification and image permission requests; then said to use it directly. No further content approval required.','blocker':'No sending-capable email connector or open mailbox found; user authorization is present but no sender account is connected.','deployment_authorized':False})
(out/'queue.json').write_text(json.dumps({'schema_version':1,'messages':queue,'next_action':'Connect the existing sender mailbox, inspect its account identity, send each queued request once, and retain provider delivery evidence. Never infer sending from local file creation.'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Prepared two authorized requests with verified recipients. Sent: 0. Sender connection still missing.')
