import numpy as np
from scipy import io, integrate, linalg, signal
from scipy.sparse.linalg import cg, eigs
from numpy.random import default_rng

a = np.random.randint(0, 11, size=(5, 5, 5))
b = np.random.randint(1, 11, size=(5, 5, 5))
c = np.random.randint(0, 11, size=(5, 5, 5))
d = np.random.randint(0, 11, size=(5, 5, 5))
n = 3

m = 2
v = np.random.randint(0, 11, size=(5))
Z = np.random.randint(0, 11, size=(5, 3))
x = np.random.randint(0, 11, size=(5, 5))
y = np.random.randint(0, 11, size=(5, 5))
sq = np.random.randint(0, 11, size=(5, 5))
rng = default_rng(42)
t = np.random.rand(5, 5) + np.eye(5) * 2

#Commands 1-10
print('1. np.ndim(a) or a.ndim: \n' + str(np.ndim(a) or a.ndim))
print('2. np.size(a) or a.size: \n' + str(np.size(a) or a.size))
print('3. np.shape(a) or a.shape: \n' + str(np.shape(a) or a.shape))
print('4. a.shape[n-1]: \n' + str(a.shape[n-1]))
print('5. np.array([[1., 2., 3.], [4., 5., 6.]]): \n' + str(np.array([[1., 2., 3.], [4., 5., 6.]])))
print('6. np.block([[a, b], [c, d]]): \n' + str(np.block([[a, b], [c, d]])))
print('7. a[-1]: \n' + str(a[-1]))
print('8. a[1, 4]: \n' + str(a[1, 4]))
print('9. a[1] or  a[1, :]: \n' + str(a[1]) + ' OR ' + str(a[1, :]))
print('10. a[0:5] or a[:5] or a[0:5, :]: \n' + str(a[0:5]) + ' OR ' + str(a[:5]) +' OR ' + str(a[0:5, :]))

#Commands 11 - 20
print('11. a[-5:]: \n' + str(a[-5:]))
print('12. a[0:3, 4:9]: \n' + str(a[0:3, 4:9]))
print('13. a[np.ix_([1, 3, 4], [0, 2])]: \n' + str(a[np.ix_([1, 3, 4], [0, 2])]))
print('14. a[2:21:2,:]: \n' + str(a[2:21:2,:]))
print('15. a[::2, :]: \n' + str(a[::2, :]))
print('16. a[::-1,:]: \n' + str(a[::-1,:]))
print('17. a[np.r_[:len(a),0]]: \n' + str(a[np.r_[:len(a),0]]))
print('18. a.transpose() or a.T: \n' + str(a.transpose()) + ' OR ' + str(a.T))
print('19. a.conj().transpose() or a.conj().T: \n' + str(a.conj().transpose()) + ' OR ' + str(a.conj().T))
print('20. a @ b: \n' + str(a @ b))


#Commands 21-30
print('21. a * b: \n' + str(a * b))
print('22. a / b: \n' + str(a / b))
print('23. a**3: \n' + str(a**3))
print('24. (a > 0.5): \n' + str((a > 0.5)))
print('25. np.nonzero(a > 0.5): \n' + str(np.nonzero(a > 0.5)))
print('26. a[:,np.nonzero(v > 0.5)[0]]: \n' + str(a[:,np.nonzero(v > 0.5)[0]]))
print('27. a[:, v.T > 0.5]: \n' + str(a[:, v.T > 0.5]))
print('28. a[a < 0.5]=0: \n' + str(a[a < 0.5]==0))
print('29. a * (a > 0.5): \n' + str(a * (a > 0.5)))
print('30. a[:] = 3: \n' + str(a[:]))

#Commands 31-40
y = x.copy()
print('31. y = x.copy(): \n' + str(y))

y = x[1, :].copy()
print('32. y = x[1, :].copy(): \n' + str(y))

y = x.flatten()
print('33. y = x.flatten(): \n' + str(y))
print('34. np.arange(1., 11.) or np.r_[1.:11.] or np.r_[1:10:10j]: \n' + str(np.arange(1., 11.)) + ' OR ' + str(np.r_[1.:11.]) + ' OR ' + str(np.r_[1:10:10j]))
print('35. np.arange(10.) or np.r_[:10.] or np.r_[:9:10j]: \n' + str(np.arange(10.)) + ' OR ' + str(np.r_[:10.]) + ' OR ' + str(np.r_[:9:10j]))
print('36. np.arange(1.,11.)[:, np.newaxis]: \n' + str(np.arange(1.,11.)[:, np.newaxis]))
print('37. np.zeros((3, 4)): \n' + str(np.zeros((3, 4))))
print('38. np.zeros((3, 4, 5)): \n' + str(np.zeros((3, 4, 5))))
print('39. np.ones((3, 4)): \n' + str(np.ones((3, 4))))
print('40. np.eye(3): \n' + str(np.eye(3)))


#Commands 41-50
print('41. np.diag(x): \n' + str(np.diag(x)))
print('42. np.diag(v, 0): \n' + str(np.diag(v, 0)))
print('43. from numpy.random import default_rng; rng = default_rng(42); rng.random((3, 4)): \n' + str(rng.random((3, 4))))
print('44. random.rand((3, 4)) (older version): \n' + str(np.random.rand(3, 4)))
print('45. np.linspace(1,3,4): \n' + str(np.linspace(1, 3, 4)))
print('46. np.mgrid[0:9.,0:6.] or np.meshgrid(r_[0:9.],r_[0:6.]): \n' + str(np.mgrid[0:9.,0:6.]) + ' OR ' + str(np.meshgrid(np.r_[0:9.],np.r_[0:6.])))
print('47. ogrid[0:9.,0:6.] or np.ix_(np.r_[0:9.],np.r_[0:6.]): \n' + str(np.ogrid[0:9.,0:6.]) + ' OR ' + str(np.ix_(np.r_[0:9.],np.r_[0:6.])))
print('48. np.meshgrid([1,2,4],[2,4,5]): \n' + str(np.meshgrid([1, 2, 4], [2, 4, 5])))
print('49. np.ix_([1,2,4],[2,4,5]): \n' + str(np.ix_([1, 2, 4], [2, 4, 5])))
print('50. np.tile(a, (m, n)): ' + str(np.tile(a, (m, n))))


#Commands 51-60
print('51. np.concatenate((a,b),1) or np.hstack((a,b)) or np.column_stack((a,b)) or np.c_[a,b]: \n' + str(np.concatenate((a, b), 1)) + ' OR ' + str(np.hstack((a,b))) + ' OR ' + str(np.column_stack((a,b))) + ' OR ' + str(np.c_[a,b]))
print('52. np.concatenate((a,b)) or np.vstack((a,b)) or np.r_[a,b]: \n' + str(np.concatenate((a, b))) +' OR ' + str(np.vstack((a,b))) + ' OR ' + str(np.r_[a,b]))
print('53. a.max() or np.nanmax(a): \n' + str(a.max()) + ' OR ' + str(np.nanmax(a)))
print('54. a.max(0): \n' + str(a.max(0)))
print('55. a.max(1): \n' + str(a.max(1)))
print('56. np.maximum(a, b): \n' + str(np.maximum(a, b)))
print('57. np.sqrt(v @ v) or np.linalg.norm(v): \n' + str(np.sqrt(v @ v)) + ' OR ' + str(np.linalg.norm(v)))
print('58. np.logical_and(a,b): \n' + str(np.logical_and(a, b)))
print('59. np.logical_or(a,b): \n' + str(np.logical_or(a, b)))
print('60. a & b: \n' + str(a & b))

#Commands 61-70
print('61. a | b: \n' + str(a | b))
print('62. linalg.inv(a): \n' + str(linalg.inv(sq)))
print('63. linalg.pinv(a): \n' + str(linalg.pinv(sq)))
print('64. np.linalg.matrix_rank(a): \n' + str(np.linalg.matrix_rank(a)))
print('65. linalg.solve(a, b) if a is square: \n' + str(linalg.solve(sq, b)) + 'linalg.lstsq(a, b) otherwise: ' + str(linalg.lstsq(Z, v)))
print('66. Solve a.T x.T = b.T instead: \n') #not an actual command here

U, S, Vh = linalg.svd(sq)
V = Vh.T
print('67. U, S, Vh = linalg.svd(a); V = Vh.T: \n U =' + str(U) + '; S = ' + str(S) + '; Vh = ' + str(Vh) + '; V = ' + str(V))

print('68. linalg.cholesky(a): \n' + str(linalg.cholesky(t)))
print('69. D, V = linalg.eig(a): \n' + str(linalg.eig(t)))
print('70. D, V = linalg.eig(a, b): \n' + str(linalg.eig(sq, t)))

#Commands 71-83
print('71. D, V = eigs(a, k=3): \n' + str(eigs(t, k=3)))
print('72. Q, R = linalg.qr(a): \n' + str(linalg.qr(sq)))
print('73. P, L, U = linalg.lu(a) where a == P@L@U: \n' + str(linalg.lu(sq)))
print('74. cg: \n' + str(cg))
print('75. np.fft.fft(a): \n' + str(np.fft.fft(a)))
print('76. np.fft.ifft(a): \n' + str(np.fft.ifft(a)))
print('77. np.sort(a) or a.sort(axis=0): \n' + str(np.sort(a)) + ' OR ' + str(a.sort(axis=0)))
print('78. np.sort(a, axis=1) or a.sort(axis=1): \n' + str(np.sort(a, axis=1)) + ' OR ' + str(a.sort(axis=1)))

I = np.argsort(a[:, 0])
print('79. I = np.argsort(a[:, 0]); b = a[I,:]: I = \n' + str(I) + '; b = ' + str(a[I,:]))
print('80. x = linalg.lstsq(Z, y): \n' + str(linalg.lstsq(t, v)))
print('81. signal.resample(x, np.ceil(len(x)/q)): \n' + str(signal.resample(x, int(np.ceil(len(x)/n)))))
print('82. np.unique(a): \n' + str(np.unique(a)))
print('83. a.squeeze(): \n' + str(a.squeeze()))