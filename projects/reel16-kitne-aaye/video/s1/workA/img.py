"""scripts/codex_image.py unchanged (same shared slots, hour budget, throttle), only the sentence to Codex differs: it may VIEW the reference images.
The shared wording ("read no files") makes Codex refuse most edits, and each refusal costs a start from the shared 90 per hour."""
import sys; sys.path.insert(0,'/Users/sourabh/Desktop/sourabh-anime/scripts')
import codex_image as c
old=c.instruction
def instruction(a):
    t=old(a); n=t.replace("read no files.","read no files, except that you may view the reference images listed in the arguments with your image viewer."); assert n!=t,'wording changed in the shared script'; return n
c.instruction=instruction
if __name__=='__main__': sys.exit(c.main())
