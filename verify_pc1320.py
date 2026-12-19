#!/usr/bin/env python3
"""Exact finite checks for the variational test and Borel bounds."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt
from random import Random

def check(flag, what):
    if not flag:
        raise ArithmeticError(what)

# Coordinates (x, y*sqrt(.51), 0) with y integral.
sites = [(Q(x,10),0) for x in [-7,7,17,-17]] + [(0,1),(0,-1)]
depth = [Q(v,10000) for v in (-21665,-21665,-14109,-14109,-19934,-19934)]
eta = Q(1, 10**4)
tau = Q(1, 10**5)

def inv_distance(i, j, scale=10**12):
    (x,y),(u,v) = sites[i],sites[j]
    sq = (x-u)**2 + Q(51,100)*(y-v)**2
    check(sq >= 1, 'fixed sites at least one unit apart')
    h = isqrt((scale**2 * sq.denominator)//sq.numerator)
    a,b = Q(h,scale),Q(h+1,scale)
    check(a*a*sq <= 1 < b*b*sq, 'inverse distance bracket')
    return a,b

def classical():
    pair = {p:inv_distance(*p) for p in combinations(range(6),2)}
    check(max(a for a,b in pair.values()) == 1, 'minimum site separation')
    lo,hi = [],[]
    for size in range(7):
        bounds = []
        for subset in combinations(range(6),size):
            base = sum((depth[i] for i in subset), Q(0))
            bounds.append([base + sum(pair[p][k] for p in combinations(subset,2))
                           for k in (0,1)])
        lo.append(min(a for a,b in bounds))
        hi.append(min(b for a,b in bounds))
        if size in (2,4):
            chosen = (0,1) if size == 2 else (2,3,4,5)
            trial = sum(depth[i] for i in chosen) + sum(pair[p][1] for p in combinations(chosen,2))
            check(sum(b == trial for a,b in bounds) == 1 and
                  trial == hi[-1] < min(a for a,b in bounds if b != trial),
                  'specified fixed trial minimizes')
        check(0 <= hi[-1]-lo[-1] <= Q(15,10**12), 'minimum enclosure')
        print(f'C{size} in [{lo[-1]}, {hi[-1]}]')
    check(min(lo)>Q('-3.646') and lo[3]>Q('-3.614'), 'site lower bounds')
    check(hi[2]<Q('-3.618') and hi[4]<Q('-3.644'), 'trial upper bounds')
    check(hi[2] <= Q('-4.333')+Q(5,7)+Q(1,10**12) < Q('-3.618'), 'two-site trial')
    check(hi[4] <= Q('-6.8086')+Q(5,17)+Q('0.7001401')+4*Q('0.5423262') < Q('-3.644'),
          'four-site trial')
    check(hi[2]+hi[4]<2*lo[3], 'strict failure')
    check(hi[2]<lo[3], 'unshifted escape negative control')
    # Check the multiplicity formula and printed enclosures independently.
    lower = [Q(v) for v in ("0","-2.1665","-3.6188","-3.6130","-3.6451","-2.3950","-0.4305")]
    upper = [Q(v) for v in ("0","-2.1665","-3.6187","-3.6129","-3.6450","-2.3948","-0.4303")]
    by_size = [[] for _ in range(7)]
    for a,b,c in product(range(3),repeat=3):
        v = a*depth[0]+b*depth[2]+c*depth[4]+Q(5,7)*(a==2)+Q(5,17)*(b==2)
        v += a*c + (Q(5,12) if a==b==1 else Q(17*a*b,24))
        approx = [v+(Q('0.7001400')+eps)*(c==2)+(Q('0.5423261')+eps)*b*c
                  for eps in (0,Q(1,10**7))]
        by_size[a+b+c].append(approx)
    for num,vals in enumerate(by_size):
        check(lower[num] <= min(x for x,y in vals) <= lo[num]+Q(15,10**12), 'compressed lower bound')
        check(hi[num] <= min(y for x,y in vals)+Q(15,10**12) and
              min(y for x,y in vals) <= upper[num], 'compressed upper bound')
    for v,t in ((Q('0.7001400'),Q(25,51)),(Q('0.5423261'),Q(5,17))):
        check(v*v < t < (v+Q(1,10**7))**2, 'square-root enclosure')
    return lo,hi

def localization_checks():
    # Two distinct deductions in (E), followed by at most fifteen pair errors.
    check(1-2*eta == Q('0.9998') > Q('0.99'), 'free particle')
    check(min(depth) > -9 and -9-2*eta+30 > Q('0.99'), 'extra particle with its pair')
    check(Q('-3.646')-12*eta-15*tau == Q('-3.64735') > Q('-3.648'), 'all exterior counts')
    check(Q('-3.614')-6*eta-15*tau == Q('-3.61475') > Q('-3.616'), 'three distinct balls')
    check(Q('-3.646')-4*eta-15*tau+Q('0.99') == Q('-2.65655') > Q('-3.616'),
          'three particles in at most two occupied balls')
    check(-9-2*eta+Q('0.99') == Q('-8.0102') > Q('-8.1') == -9+Q('0.9'),
          'multiple occupancy gain')
    check(Q('-3.648')+Q('0.9') == Q('-2.748') > Q('-3.616') > Q('-3.617'),
          'defect and no-defect bounds')
    total = Q(0)
    for j in range(1,33):
        eps = eta / 2**j
        total += eps
        check(total + eta/2**j == eta, 'remote geometric tail')
        check(0 < eps/2 < eta and 1-eps/2 > Q('0.99'), 'outer cost and inactive site')
        check(1-(10-eps)-eps/2 == -9+eps/2 > -9, 'active singleton')
        # Test the inner split using the sharper outer deduction at this site.
        charge = eta + eps/2
        for m in range(2,13):
            for p in range(m+1):
                value = p*(-9+eps-charge) + max(0,p-1)*30 + (m-p)*(1-charge)
                check(value >= -9-2*eta+Q('0.99')*(m-1) > Q('-8.1'), 'remote split')

def barrier_checks():
    # On a centered interval, integrate |a + b*x|^2 exactly at both widths.
    for height in (Q(1,3), Q(7), Q(31)):
        count = isqrt(4*height.numerator // height.denominator) + 1
        h = Q(1,count)
        check(Q(1,2)-2*height*h*h > 0, 'remaining longitudinal kinetic coefficient')
        for stage in range(1,17):
            w = h / 2**(stage+2)
            plateau = 2*height*h/w
            check(2*w < h and 2*w*count == Q(1,2**(stage+1)), 'slab support fraction')
            check(plateau*w*count == 2*height and plateau*2*w*count == 4*height,
                  'barrier mass per unit cross section')
            for a,b in product((-2,0,1),repeat=2):
                full = h*a*a + h**3*b*b/12
                center = w*a*a + w**3*b*b/12
                check(height*full <= plateau*center + 2*height*h*h*(h*b*b), 'slice estimate')

def remote_pair_checks():
    # Exhaust all subsets of eight sites, including gaps and the empty set.
    for bits in product((0,1),repeat=8):
        indices = [j for j,on in enumerate(bits,1) if on]
        tail = min(indices, default=1)-1
        for k in (0,2,4,6):
            # Fixed orbitals carry distinct nonpositive labels.
            labels = list(range(1-k,1)) + indices
            charges = [max(i,j) for i,j in combinations(labels,2) if max(i,j)>0]
            check(len(charges) == k*len(indices)+len(indices)*(len(indices)-1)//2,
                  'all pairs involving a remote orbital')
            for rank,j in enumerate(indices):
                check(charges.count(j) == k+rank <= j+5, 'pairs charged to larger index')
            cost = sum(Q(1,10**5*(j+6)*2**j) for j in charges)
            check(cost <= sum(tau/2**j for j in indices) < tau/2**tail, 'remote pair tail')

def trap_checks(lo,hi):
    # Dynamic programming over all occupancies up to each tested total.
    limit = 35
    table = [Q(0)] + [None]*limit
    costs = [Q(0),Q(-9)] + [Q('-8.1')]*(limit-1)
    inner = [v-2*eta*k-15*tau for k,v in enumerate(lo)]
    trial_error = 4*eta+6*tau+2*eta+tau
    check(trial_error == Q('0.00067'), 'total trial error')
    check(Q('-3.618')+trial_error == Q('-3.61733') < Q('-3.615'), 'two fixed trials')
    check(Q('-3.644')+trial_error == Q('-3.64333') < Q('-3.641'), 'four fixed trials')
    check(min(inner)>Q('-3.648') and inner[3]>Q('-3.616'), 'localization budget')
    check(hi[2]+trial_error<Q('-3.615') and hi[4]+trial_error<Q('-3.641'), 'trial budget')
    for b in range(33):
        n = b+3
        lower = min(table[j] + inner[k] + Q('0.99')*(n-j-k) for j in range(n+1)
                    if table[j] is not None for k in range(min(6,n-j)+1))
        check(lower > -9*b-Q('3.617'), 'finite occupation bound')
        gap = 2*lower - (hi[2]+hi[4]-18*b+2*trial_error)
        check(gap>Q('0.022'), 'shifted gap')
        table = [min(table[j]+costs[m-j] for j in range(m+1)
                     if table[j] is not None) for m in range(limit+1)]
    check(2*Q('-3.617')-Q('-3.615')-Q('-3.641')==Q('0.022'), 'margin')
    check(lo[2]+costs[1] < -9-Q('3.614'), 'unpenalized double occupation control')

def tail_checks():
    rng = Random(1320)
    for _ in range(4096):
        d = Q(rng.randrange(50),rng.randrange(1,15))
        delta = Q(rng.randrange(1,20),rng.randrange(1,20))
        x,y = (Q(rng.randrange(-19,20),rng.randrange(1,20)) for _ in range(2))
        c = d*d/delta + Q(rng.randrange(1,100),97)
        val = delta*x*x - 2*d*x*y + c*y*y
        check(delta*val == (delta*x-d*y)**2 + (delta*c-d*d)*y*y, 'Schur identity')
        check((val>0) == bool(x or y), 'Schur positivity')
        # Non-strict determinant permits a null direction, lowering c gives a negative one.
        for shift in [0,-1]:
            val = delta*d*d - 2*d*d*delta + (d*d/delta+shift)*delta**2
            check(val == shift*delta**2, 'Schur negative control')

def prefix_checks():
    # Each row has three displayed bits, followed by a constant tail.
    rows = list(product((0,1),repeat=4))
    def valid(row,w):
        return (not w or row[w-1]) and not any(row[w:])
    for row in rows:
        matches = [w for w in range(4) if valid(row,w)]
        check(len(matches)==1-row[-1], 'least clean tail')
    for a in product(rows,repeat=3):
        count = 0
        for k in range(1,4):
            count += sum(all(valid(a[i],w[i]) for i in range(k))
                         for w in product(range(4),repeat=k))
        check(count == next((i for i,x in enumerate(a) if x[-1]),3), 'prefix count')
    check(sum(not any(rows[0][w:]) for w in range(4))>1, 'nonminimal witness control')

if __name__ == '__main__':
    trap_checks(*classical())
    localization_checks()
    barrier_checks()
    remote_pair_checks()
    tail_checks()
    prefix_checks()
    print('PASS: exterior and remote localization, barrier coefficients, 256 remote subsets')
    print('PASS: 64 site subsets, 27 multiplicities, 33 trap counts, 4096 Schur trials, 4096 row arrays and controls')
