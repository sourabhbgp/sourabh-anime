import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/ana.py').read().split("if __name__")[0])
sr = A[:,2]*A[:,3]; print('room scale monotone:', bool((np.diff(sr) <= 1e-9).all()), 'rho monotone:', bool((np.diff(A[:,3])>=-1e-9).all()))
for k, nm in ((5, 'mother'), (6, 'son'), (7, 'hands')):
    fs = A[A[:, k] > 0.05]; print(nm, 'under wood:', len(fs), 'sharp(dof<1.5):', int(((A[:, k] > 0.05) & (A[:, 4] < 1.5)).sum()), (int(fs[0, 0]), int(fs[-1, 0])) if len(fs) else '')
neg = A[A[:,8] < 3]; print('room margin min %.1f at %d; frames <3: %d' % (A[:,8].min(), int(A[A[:,8].argmin(),0]), len(neg)), neg[:,0].astype(int)[:12])
ok = A[:, 9] >= 2; print('wall plate covers through', int(A[np.where(~ok)[0][0]-1,0]) if (~ok).any() else 'end', ' sw there %.2f' % A[np.where(~ok)[0][0]-1,2] if (~ok).any() else '')
