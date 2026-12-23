"""Publish one video as an Instagram Story through the official API (no link sticker: the API has none). Usage: python3 scripts/ig_story.py VIDEO --post"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ig_api as api, ig_publish as P
env = api.load_env(); v = sys.argv[1]
print('account', api.get(env['IG_USER_ID'], env['FB_PAGE_TOKEN'], fields='username')['username'], os.path.getsize(v))
if '--post' not in sys.argv: sys.exit('dry run')
c = api.post(f"{env['IG_USER_ID']}/media", env['FB_PAGE_TOKEN'], {'media_type': 'STORIES', 'upload_type': 'resumable', 'is_ai_generated': 'true'})
cid = c['id']; print('container', cid, flush=True)
P.upload(c.get('uri') or f"{api.RUPLOAD}/{cid}", v, env, cid, os.path.getsize(v))
P.wait_finished(cid, env, 5, 600); P.publish(cid, env)
