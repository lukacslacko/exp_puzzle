/* Small orthographic depth buffer, for offline viewing without a 3D library. */
const sub = (a,b) => a.map((v,i)=>v-b[i]);
const cross = (a,b) => [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const dot = (a,b) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const hex = (str) => [1,3,5].map(i=>parseInt(str.slice(i,i+2),16));
function solid(faces) {
  const ids=new Map(), pts=[];
  const triangles=faces.map(face=>face.map(v=>{
    const key=v.join(',');
    if(!ids.has(key)) {ids.set(key,pts.length);pts.push(v);}
    return ids.get(key);
  }));
  return {pts,triangles};
}
async function stl(path, map=v=>v){
  const res=await fetch(path);
  if(!res.ok) throw Error(path+' '+res.status);
  const bytes=new DataView(await res.arrayBuffer()), count=bytes.getUint32(80,true);
  const faces=[];
  for(let i=0;i<count;i++){
    const start=96+i*50;
    faces.push([0,12,24].map(offset=>map([0,4,8].map(j=>bytes.getFloat32(start+offset+j,true)))));
  }
  return solid(faces);
}
class View {
  constructor(canvas, repaint){
    this.canvas=canvas;
    this.ctx=canvas.getContext('2d');
    this.reset();
    let drag;
    canvas.onpointerdown=e=>{
      canvas.setPointerCapture(e.pointerId);
      drag=[e.clientX,e.clientY,this.yaw,this.pitch];
    };
    canvas.onpointermove=e=>{
      if(!drag) return;
      this.yaw=drag[2]-(e.clientX-drag[0])*.012;
      this.pitch=Math.min(1.56,Math.max(-1.56,drag[3]+(e.clientY-drag[1])*.012));
      repaint();
    };
    canvas.onpointerup=canvas.onlostpointercapture=()=>drag=null;
    this.resize=new ResizeObserver(()=>repaint());
    this.resize.observe(canvas);
  }
  reset(){this.yaw=.59;this.pitch=.54;}
  begin(bounds,focus){
    const c=this.canvas,d=Math.min(2,window.devicePixelRatio || 1);
    const w=this.w=Math.max(1,Math.floor(c.clientWidth*d));
    const h=this.h=Math.max(1,Math.floor(c.clientHeight*d));
    if(c.width!==w||c.height!==h||!this.im){
      c.width=w;c.height=h;
      this.im=this.ctx.createImageData(w,h);
      this.depth=new Float32Array(w*h);
    }
    this.depth.fill(-Infinity);this.im.data.fill(0);
    const ca=Math.cos(this.yaw),sa=Math.sin(this.yaw),ce=Math.cos(this.pitch),se=Math.sin(this.pitch);
    this.axis=[[ca,sa,0],[-se*sa,se*ca,ce],[ce*sa,-ce*ca,se]];
    this.scale=Math.min(w/bounds[0],h/bounds[1]);
    this.project=p=>{
      const delta=sub(p,focus);
      return [w/2+this.scale*dot(delta,this.axis[0]),h/2-this.scale*dot(delta,this.axis[1]),dot(delta,this.axis[2])];
    };
  }
  draw(mesh,transform,paint){
    const pts=mesh.pts.map(transform),p=pts.map(this.project);
    const light=[.25,-.52,.81], base=hex(paint);
    for(const [i,j,k] of mesh.triangles){
      const a=p[i],b=p[j],c=p[k];
      const dx=b[0]-a[0],dy=b[1]-a[1],ex=c[0]-a[0],ey=c[1]-a[1];
      const det=dx*ey-ex*dy;
      if(det>=-1e-6) continue;
      const n=cross(sub(pts[j],pts[i]),sub(pts[k],pts[i]));
      const len=Math.hypot(...n);
      const f=.68+.41*dot(n,light)/len+.09*dot(n,this.axis[2])/len;
      const [r,g,bl]=base.map(v=>v*f+5);
      const x0=Math.max(0,Math.ceil(Math.min(a[0],b[0],c[0]))),x1=Math.min(this.w-1,Math.max(a[0],b[0],c[0]));
      const y0=Math.max(0,Math.ceil(Math.min(a[1],b[1],c[1]))),y1=Math.min(this.h-1,Math.max(a[1],b[1],c[1]));
      const data=this.im.data;
      for(let y=y0;y<=y1;y++) for(let x=x0;x<=x1;x++){
        const u=((x-a[0])*ey-(y-a[1])*ex)/det, v=(dx*(y-a[1])-dy*(x-a[0]))/det;
        if(u< -1e-6||v< -1e-6||u+v>1.000001) continue;
        const z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]),o=x+y*this.w;
        if(z<this.depth[o]+.0001) continue;
        this.depth[o]=z;
        const t=o*4;data[t]=r;data[t+1]=g;data[t+2]=bl;data[t+3]=255;
      }
    }
  }
  end(){this.ctx.putImageData(this.im,0,0);}
}
