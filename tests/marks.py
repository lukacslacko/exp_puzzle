"""Independent shortest-path and legal-choice checks for the engraved rule.

Run with Playwright Chromium. The local pure decisions in docs/marks.js
run without the site or a stored schedule, on all legal marked positions.
"""
from collections import deque
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.moves import neighbours, solution


def distances(n,m,goal):
    start = (goal,)*n
    queue = deque([start])
    dist = {start:0}
    while queue:
        q = queue.popleft()
        for p in neighbours(q,m):
            if p not in dist:
                queue.append(p)
                dist[p] = dist[q]+1
    # A legal station tuple has an initial block of dots and every
    # remaining station is free to take any value from 0 through m-1.
    assert len(dist)==sum(m**i for i in range(n+1))
    return dist


def schedules(page,n,m,short=False):
    p = [0]*n
    path = [p.copy()]
    for i,t in solution(n,m,short):
        p[i] = None if t=='out' else t
        path.append(p.copy())
    multi = page.evaluate('''([path,m]) => {
      const states=path.map(p=>p.map(x=>x===null?Infinity:x));
      const extra=[];
      for(let t=0;t<states.length;t++){
        const p=states[t],cost=remaining(p,m);
        if(cost.open!==states.length-1-t||cost.close!==t)
          throw Error('remaining count at '+t);
        for(const opening of [true,false]){
          const q=states[t+(opening?1:-1)],r=readMarks(p,m,opening);
          if(!q){
            if(r.i!==-1)throw Error('end state');
          }else if(r.i<0||p[r.i]===r.to||q.some((x,i)=>x!==(i===r.i?r.to:p[i]))||
                   !availableSlides(p,m,opening).some(v=>v.i===r.i&&v.to===r.to)){
            throw Error('wrong slide at '+t+' '+opening);
          }
        }
        if(p.every(Number.isFinite)){
          const count=new Set(availableSlides(p,m,true).map(v=>v.i)).size;
          if(count>3||count<(t?2:1))throw Error('wrong options at '+t);
          if(count===3)extra.push(t);
        }
      }
      return extra;
    }''',[path,m])
    if short:
        assert not multi
        return len(path)-1,0
    if (n,m)==(4,3):
        assert multi==[12,13,26,27,33,34,40,41]
    b=m-1
    assert len(multi)==b*(b**(n-1)-(n-1)*b+n-2)//(b-1)**2
    return len(path)-1,len(multi)


def graph(page,n,m):
    # Enumerate in order of the number of *non-dot* digits. This permits
    # compact independent indexing of the decisions made in the browser.
    codes = page.evaluate('''([n,m])=>{
      const parts=[];
      for(let len=0;len<=n;len++){
        let str='';
        for(let val=0;val<m**len;val++){
          let p=Array(n).fill(m),v=val;
          for(let i=n-1;i>=n-len;i--){ p[i]=v%m;v=Math.floor(v/m); }
          for(const opening of [false,true]){
            const {i,to}=readMarks(p,m,opening);
            str+=String.fromCharCode(32+(i<0?0:1+10*i+(to===Infinity?9:to)));
          }
          let mask=0;
          for(const {i} of availableSlides(p,m,true))mask|=1<<i;
          str+=String.fromCharCode(32+mask);
          const cost=remaining(p,m);
          for(const d of [cost.close,cost.open])
            str+=String.fromCharCode(32+Math.floor(d/256),32+d%256);
        }
        parts.push(str);
      }
      return parts.join('');
    }''',[n,m])
    assert max((ord(c)-32).bit_count() for c in codes[2::7])==2+(n-1)//2
    for opening,goal in enumerate((0,m)):
        dist = distances(n,m,goal)
        assert len(codes)==7*len(dist)
        for q,depth in dist.items():
            index=0
            for v in q:
                if v<m:index=m*index+v+1
            move=ord(codes[7*index+opening])-33
            j=7*index+3+2*opening
            cost=256*(ord(codes[j])-32)+ord(codes[j+1])-32
            assert cost==depth+(n-1+int(not depth) if opening else 0), (q,cost,depth)
            if not depth:
                assert move==(-1 if not opening else 10*(n-1)+9)
                continue
            i,t=divmod(move,10)
            if t==9:
                assert opening and i==n-1
                t=m
            new=q[:i]+(t,)+q[i+1:]
            assert dist[new]==depth-1, (q,new,goal)
            if not opening:
                legal=list(neighbours(q,m))
                assert new in legal
                movable={next(j for j in range(n) if p[j]!=q[j]) for p in legal}
                assert ord(codes[7*index+2])-32==sum(1<<j for j in movable)
            else:
                assert new in neighbours(q,m)
        del dist
    return len(codes)//7


if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        page=browser.new_page()
        page.add_script_tag(path='docs/marks.js')
        total=0
        for m in (3,5):
            for n in range(2,9):
                length,branches=schedules(page,n,m)
                states=graph(page,n,m)
                total+=states
                print(n,m,length,'steps',branches,'third choices',states,'states',flush=True)
        print(total,'station states verified in both directions')
        browser.close()
