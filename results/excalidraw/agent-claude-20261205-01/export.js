async (page) => {
  const source = [
{"type":"cameraUpdate","width":1680,"height":1260,"x":-25,"y":-110},
{"type":"text","id":"title","x":315,"y":8,"text":"kubectl apply -f deployment.yaml: how a Deployment becomes two running Pods","fontSize":26},
{"type":"rectangle","id":"cluster","x":315,"y":60,"width":1290,"height":985,"backgroundColor":"#f8f9fa","fillStyle":"solid","strokeColor":"#868e96","strokeStyle":"dashed","roundness":{"type":3}},
{"type":"text","id":"cluster_t","x":335,"y":70,"text":"Kubernetes cluster","fontSize":22,"strokeColor":"#495057"},
{"type":"rectangle","id":"cp","x":340,"y":110,"width":1245,"height":460,"backgroundColor":"#e5dbff","fillStyle":"solid","strokeColor":"#8b5cf6","strokeWidth":1,"opacity":45,"roundness":{"type":3}},
{"type":"text","id":"cp_t","x":360,"y":120,"text":"Control plane","fontSize":20,"strokeColor":"#6d28d9"},
{"type":"rectangle","id":"api","x":360,"y":470,"width":1205,"height":70,"backgroundColor":"#a5d8ff","fillStyle":"solid","strokeColor":"#4a9eed","roundness":{"type":3},"label":{"text":"API server","fontSize":24}},
{"type":"text","id":"dev_t","x":20,"y":410,"text":"Developer machine\n(outside the cluster)","fontSize":16,"strokeColor":"#757575"},
{"type":"rectangle","id":"kubectl","x":20,"y":465,"width":180,"height":80,"backgroundColor":"#ffd8a8","fillStyle":"solid","strokeColor":"#f59e0b","roundness":{"type":3},"label":{"text":"kubectl apply -f\ndeployment.yaml","fontSize":16}},
{"type":"arrow","id":"a_submit","x":200,"y":505,"width":160,"height":0,"points":[[0,0],[160,0]],"strokeColor":"#c2410c","endArrowhead":"arrow"},
{"type":"text","id":"l_submit","x":208,"y":455,"text":"1. submit\nDeployment","fontSize":16,"strokeColor":"#c2410c"},
{"type":"rectangle","id":"yaml","x":20,"y":575,"width":180,"height":90,"backgroundColor":"#fff3bf","fillStyle":"solid","strokeColor":"#f59e0b","strokeWidth":1,"label":{"text":"deployment.yaml\nkind: Deployment\nreplicas: 2","fontSize":16}},
{"type":"rectangle","id":"etcd","x":360,"y":225,"width":160,"height":80,"backgroundColor":"#c3fae8","fillStyle":"solid","strokeColor":"#0c8599","roundness":{"type":3},"label":{"text":"etcd","fontSize":22}},
{"type":"arrow","id":"a_etcd","x":385,"y":470,"width":0,"height":-165,"points":[[0,0],[0,-165]],"strokeColor":"#1e1e1e","startArrowhead":"arrow","endArrowhead":"arrow"},
{"type":"text","id":"l_etcd","x":397,"y":362,"text":"read / write\ncluster state","fontSize":18},
{"type":"rectangle","id":"cm","x":550,"y":160,"width":620,"height":170,"backgroundColor":"#ffffff","fillStyle":"solid","strokeColor":"#8b5cf6","roundness":{"type":3}},
{"type":"text","id":"cm_t","x":570,"y":172,"text":"Controller manager","fontSize":20,"strokeColor":"#6d28d9"},
{"type":"rectangle","id":"dc","x":570,"y":235,"width":270,"height":70,"backgroundColor":"#d0bfff","fillStyle":"solid","strokeColor":"#8b5cf6","roundness":{"type":3},"label":{"text":"Deployment controller","fontSize":18}},
{"type":"arrow","id":"a_dc_w","x":590,"y":305,"width":0,"height":165,"points":[[0,0],[0,165]],"strokeColor":"#1971c2","strokeStyle":"dashed","endArrowhead":"arrow"},
{"type":"text","id":"l_dc_w","x":600,"y":362,"text":"watch\nDeployments","fontSize":18,"strokeColor":"#1971c2"},
{"type":"arrow","id":"a_dc_c","x":715,"y":305,"width":0,"height":165,"points":[[0,0],[0,165]],"strokeColor":"#c2410c","endArrowhead":"arrow"},
{"type":"text","id":"l_dc_c","x":725,"y":362,"text":"2. create\nReplicaSet","fontSize":18,"strokeColor":"#c2410c"},
{"type":"rectangle","id":"rc","x":880,"y":235,"width":270,"height":70,"backgroundColor":"#d0bfff","fillStyle":"solid","strokeColor":"#8b5cf6","roundness":{"type":3},"label":{"text":"ReplicaSet controller","fontSize":18}},
{"type":"arrow","id":"a_rc_w","x":900,"y":305,"width":0,"height":165,"points":[[0,0],[0,165]],"strokeColor":"#1971c2","strokeStyle":"dashed","endArrowhead":"arrow"},
{"type":"text","id":"l_rc_w","x":910,"y":362,"text":"watch\nReplicaSets","fontSize":18,"strokeColor":"#1971c2"},
{"type":"arrow","id":"a_rc_c","x":1025,"y":305,"width":0,"height":165,"points":[[0,0],[0,165]],"strokeColor":"#c2410c","endArrowhead":"arrow"},
{"type":"text","id":"l_rc_c","x":1035,"y":362,"text":"3. create\n2 Pods","fontSize":18,"strokeColor":"#c2410c"},
{"type":"rectangle","id":"sched","x":1280,"y":225,"width":285,"height":80,"backgroundColor":"#d0bfff","fillStyle":"solid","strokeColor":"#8b5cf6","roundness":{"type":3},"label":{"text":"Scheduler","fontSize":22}},
{"type":"arrow","id":"a_s_w","x":1300,"y":305,"width":0,"height":165,"points":[[0,0],[0,165]],"strokeColor":"#1971c2","strokeStyle":"dashed","endArrowhead":"arrow"},
{"type":"text","id":"l_s_w","x":1310,"y":350,"text":"watch\nunassigned\nPods","fontSize":18,"strokeColor":"#1971c2"},
{"type":"arrow","id":"a_s_c","x":1430,"y":305,"width":0,"height":165,"points":[[0,0],[0,165]],"strokeColor":"#c2410c","endArrowhead":"arrow"},
{"type":"text","id":"l_s_c","x":1440,"y":350,"text":"4. assign\nnode to\neach Pod","fontSize":18,"strokeColor":"#c2410c"},
{"type":"rectangle","id":"w1","x":360,"y":660,"width":580,"height":350,"backgroundColor":"#d3f9d8","fillStyle":"solid","strokeColor":"#22c55e","strokeWidth":1,"opacity":50,"roundness":{"type":3}},
{"type":"text","id":"w1_t","x":380,"y":670,"text":"Worker node 1","fontSize":20,"strokeColor":"#15803d"},
{"type":"rectangle","id":"k1","x":385,"y":715,"width":180,"height":70,"backgroundColor":"#b2f2bb","fillStyle":"solid","strokeColor":"#15803d","roundness":{"type":3},"label":{"text":"kubelet","fontSize":20}},
{"type":"arrow","id":"a_k1_w","x":475,"y":715,"width":0,"height":-175,"points":[[0,0],[0,-175]],"strokeColor":"#1971c2","strokeStyle":"dashed","endArrowhead":"arrow"},
{"type":"text","id":"l_k1_w","x":487,"y":592,"text":"watch Pods assigned\nto this node","fontSize":18,"strokeColor":"#1971c2"},
{"type":"rectangle","id":"r1","x":385,"y":885,"width":180,"height":70,"backgroundColor":"#ffd8a8","fillStyle":"solid","strokeColor":"#f59e0b","roundness":{"type":3},"label":{"text":"container\nruntime","fontSize":18}},
{"type":"arrow","id":"a_k1_r","x":475,"y":785,"width":0,"height":100,"points":[[0,0],[0,100]],"strokeColor":"#c2410c","endArrowhead":"arrow"},
{"type":"text","id":"l_k1_r","x":487,"y":812,"text":"5. start\ncontainer","fontSize":18,"strokeColor":"#c2410c"},
{"type":"rectangle","id":"p1","x":645,"y":790,"width":270,"height":200,"backgroundColor":"#fff3bf","fillStyle":"solid","strokeColor":"#f59e0b","roundness":{"type":3}},
{"type":"text","id":"p1_t","x":665,"y":802,"text":"Pod (replica 1)","fontSize":20,"strokeColor":"#b45309"},
{"type":"rectangle","id":"c1","x":675,"y":865,"width":210,"height":110,"backgroundColor":"#a5d8ff","fillStyle":"solid","strokeColor":"#4a9eed","roundness":{"type":3},"label":{"text":"application\ncontainer","fontSize":18}},
{"type":"arrow","id":"a_r1_c","x":565,"y":920,"width":110,"height":0,"points":[[0,0],[110,0]],"strokeColor":"#c2410c","endArrowhead":"arrow"},
{"type":"text","id":"l_r1_c","x":583,"y":890,"text":"runs","fontSize":18,"strokeColor":"#c2410c"},
{"type":"rectangle","id":"w2","x":985,"y":660,"width":580,"height":350,"backgroundColor":"#d3f9d8","fillStyle":"solid","strokeColor":"#22c55e","strokeWidth":1,"opacity":50,"roundness":{"type":3}},
{"type":"text","id":"w2_t","x":1005,"y":670,"text":"Worker node 2","fontSize":20,"strokeColor":"#15803d"},
{"type":"rectangle","id":"k2","x":1010,"y":715,"width":180,"height":70,"backgroundColor":"#b2f2bb","fillStyle":"solid","strokeColor":"#15803d","roundness":{"type":3},"label":{"text":"kubelet","fontSize":20}},
{"type":"arrow","id":"a_k2_w","x":1100,"y":715,"width":0,"height":-175,"points":[[0,0],[0,-175]],"strokeColor":"#1971c2","strokeStyle":"dashed","endArrowhead":"arrow"},
{"type":"text","id":"l_k2_w","x":1112,"y":592,"text":"watch Pods assigned\nto this node","fontSize":18,"strokeColor":"#1971c2"},
{"type":"rectangle","id":"r2","x":1010,"y":885,"width":180,"height":70,"backgroundColor":"#ffd8a8","fillStyle":"solid","strokeColor":"#f59e0b","roundness":{"type":3},"label":{"text":"container\nruntime","fontSize":18}},
{"type":"arrow","id":"a_k2_r","x":1100,"y":785,"width":0,"height":100,"points":[[0,0],[0,100]],"strokeColor":"#c2410c","endArrowhead":"arrow"},
{"type":"text","id":"l_k2_r","x":1112,"y":812,"text":"5. start\ncontainer","fontSize":18,"strokeColor":"#c2410c"},
{"type":"rectangle","id":"p2","x":1270,"y":790,"width":270,"height":200,"backgroundColor":"#fff3bf","fillStyle":"solid","strokeColor":"#f59e0b","roundness":{"type":3}},
{"type":"text","id":"p2_t","x":1290,"y":802,"text":"Pod (replica 2)","fontSize":20,"strokeColor":"#b45309"},
{"type":"rectangle","id":"c2","x":1300,"y":865,"width":210,"height":110,"backgroundColor":"#a5d8ff","fillStyle":"solid","strokeColor":"#4a9eed","roundness":{"type":3},"label":{"text":"application\ncontainer","fontSize":18}},
{"type":"arrow","id":"a_r2_c","x":1190,"y":920,"width":110,"height":0,"points":[[0,0],[110,0]],"strokeColor":"#c2410c","endArrowhead":"arrow"},
{"type":"text","id":"l_r2_c","x":1208,"y":890,"text":"runs","fontSize":18,"strokeColor":"#c2410c"},
{"type":"text","id":"lg_t","x":20,"y":720,"text":"Legend","fontSize":18},
{"type":"arrow","id":"lg_w","x":20,"y":770,"width":60,"height":0,"points":[[0,0],[60,0]],"strokeColor":"#1971c2","strokeStyle":"dashed","endArrowhead":"arrow"},
{"type":"text","id":"lg_wt","x":92,"y":760,"text":"watch (read)","fontSize":16,"strokeColor":"#1971c2"},
{"type":"arrow","id":"lg_c","x":20,"y":805,"width":60,"height":0,"points":[[0,0],[60,0]],"strokeColor":"#c2410c","endArrowhead":"arrow"},
{"type":"text","id":"lg_ct","x":92,"y":795,"text":"write / act","fontSize":16,"strokeColor":"#c2410c"},
{"type":"text","id":"lg_n","x":20,"y":835,"text":"Arrows point from\ncaller to target.\nNumbers show order.","fontSize":16,"strokeColor":"#757575"}
  ];
  const OUT = '/private/tmp/db-excalidraw-claude/runwork/out/';
  const info = await page.evaluate(async (source) => {
    const VER = '0.18.0';
    window.EXCALIDRAW_ASSET_PATH = `https://esm.sh/@excalidraw/excalidraw@${VER}/dist/prod/`;
    const lib = await import(`https://esm.sh/@excalidraw/excalidraw@${VER}`);
    const skeleton = source.filter((e) => e.type !== 'cameraUpdate');
    const elements = lib.convertToExcalidrawElements(skeleton, { regenerateIds: false });
    const appState = { exportBackground: true, viewBackgroundColor: '#ffffff', exportWithDarkMode: false };
    const svgEl = await lib.exportToSvg({ elements, appState, files: null, exportPadding: 24 });
    const svg = new XMLSerializer().serializeToString(svgEl);
    const blob = await lib.exportToBlob({
      elements, appState, files: null, mimeType: 'image/png', exportPadding: 24,
      getDimensions: (w, h) => ({ width: w * 2, height: h * 2, scale: 2 }),
    });
    const scene = JSON.stringify({
      type: 'excalidraw', version: 2, source: 'https://excalidraw.com',
      elements, appState: { viewBackgroundColor: '#ffffff', gridSize: null }, files: {},
    }, null, 2);
    window.__files = {
      'diagram.svg': new Blob([svg], { type: 'image/svg+xml' }),
      'diagram.png': blob,
      'diagram.excalidraw': new Blob([scene], { type: 'application/json' }),
    };
    return {
      inCount: source.length, skeletonCount: skeleton.length, outCount: elements.length,
      svgBytes: svg.length, pngBytes: blob.size, pngType: blob.type,
      svgSize: [svgEl.getAttribute('width'), svgEl.getAttribute('height')],
      fontsInSvg: (svg.match(/font-family:\s*([^;]+);/g) || []).slice(0, 5),
    };
  }, source);
  const saved = {};
  for (const name of ['diagram.svg', 'diagram.png', 'diagram.excalidraw']) {
    const [download] = await Promise.all([
      page.waitForEvent('download', { timeout: 30000 }),
      page.evaluate((n) => {
        const a = document.createElement('a');
        a.href = URL.createObjectURL(window.__files[n]);
        a.download = n;
        document.body.appendChild(a);
        a.click();
        a.remove();
      }, name),
    ]);
    await download.saveAs(OUT + name);
    saved[name] = await download.failure() || 'ok';
  }
  return { info, saved };
}
