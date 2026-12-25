import subprocess
I='https://api.nga.gov/iiif/%s/full/!3000,3000/0/default.jpg'
P={'widener':dict(raph='314c647b-d36f-430c-8450-1ec66c05037a',verm='c948cf32-e6c7-41a0-a053-0ad0562960c4',mill='b9d543b3-e55a-490c-b72e-5b038071bc9c',rlady='5ba544cc-c2d9-4991-92fb-4fee13768524',bell='3a640014-a2f0-4cd4-b440-979f62316da2',tit='3ac12dea-a484-485d-9fc2-0b4a6841515b',grec='db862e1d-b007-4411-98bc-7460e9ea8dee',torr='5136b9e2-a5e9-406f-9c89-0a36c12a7f19',turn='c1e33e8d-ffe4-4d20-a267-87ffcf94f7ce',const='c49fa4a0-1e3a-4038-b7dd-ad9036146e73'),
'clark':dict(dance='5aabd016-748d-4f81-855d-7963dc5a62b4',gain='7132e79c-0d5b-4ed2-b2a3-69ff02885912',rmus='223524b5-ba54-4b89-8bed-3940e68a4f91',corot='d9d65cb2-eb39-4653-ba03-d162884a76fa')}
for v,d in P.items():
    for k,i in d.items(): print(v,k,subprocess.run(['curl','-s','-f','-m','90','-o',f'{v}/img/{k}.jpg',I%i]).returncode)
