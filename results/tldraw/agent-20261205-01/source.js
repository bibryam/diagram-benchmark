// Kubernetes "kubectl apply" diagram, drawn with the tldraw SDK editor API.
// Written by the host agent from PROMPT.md. draw(editor, tl) creates every shape.
export default function draw(editor, tl) {
  const { createShapeId, toRichText } = tl
  const boxes = {}
  const box = (key, x, y, w, h, label, o = {}) => {
    const id = createShapeId(key)
    boxes[key] = { id, x, y, w, h }
    editor.createShape({
      id, type: 'geo', x, y,
      props: {
        geo: o.geo || 'rectangle', w, h, richText: toRichText(label),
        color: o.color || 'black', fill: o.fill || 'semi', dash: o.dash || 'solid',
        size: o.size || 's', font: 'sans', align: 'middle', verticalAlign: o.top ? 'start' : 'middle',
      },
    })
    return id
  }
  const arrow = (from, to, label, o = {}) => {
    const a = boxes[from], b = boxes[to]
    const id = createShapeId(from + '-' + to)
    editor.createShape({
      id, type: 'arrow', x: 0, y: 0,
      props: {
        start: { x: a.x + a.w / 2, y: a.y + a.h / 2 }, end: { x: b.x + b.w / 2, y: b.y + b.h / 2 },
        richText: toRichText(label), color: o.color || 'black', size: 's', font: 'sans',
        bend: o.bend || 0, dash: o.dash || 'solid',
        arrowheadStart: o.both ? 'arrow' : 'none', arrowheadEnd: 'arrow',
      },
    })
    for (const [terminal, target] of [['start', a], ['end', b]]) {
      editor.createBinding({
        type: 'arrow', fromId: id, toId: target.id,
        props: { terminal, normalizedAnchor: { x: 0.5, y: 0.5 }, isExact: false, isPrecise: false },
      })
    }
  }

  // Title
  editor.createShape({
    id: createShapeId('title'), type: 'text', x: 230, y: -110,
    props: { richText: toRichText('kubectl apply -f deployment.yaml  (Deployment, replicas: 2)'), size: 'l', font: 'sans', autoSize: true },
  })

  // Containers (drawn first so they sit underneath)
  box('cluster', 230, 0, 1180, 1010, 'Kubernetes cluster', { top: true, fill: 'none', color: 'grey', dash: 'dashed', size: 'm' })
  box('cp', 260, 40, 820, 520, 'Control plane', { top: true, fill: 'none', color: 'blue', size: 'm' })
  box('cm', 580, 80, 460, 290, 'Controller manager', { top: true, fill: 'none', color: 'violet' })
  box('objs', 1120, 40, 260, 520, 'API objects (stored in etcd)', { top: true, fill: 'none', color: 'grey', dash: 'dotted' })
  box('w1', 260, 640, 520, 340, 'Worker node 1', { top: true, fill: 'none', color: 'green', size: 'm' })
  box('w2', 840, 640, 520, 340, 'Worker node 2', { top: true, fill: 'none', color: 'green', size: 'm' })

  // Outside the cluster
  box('kubectl', -60, 230, 180, 80, 'kubectl\n(developer laptop)', { color: 'black', fill: 'none' })

  // Control plane
  box('api', 300, 220, 200, 120, 'API server', { color: 'blue', fill: 'solid' })
  box('etcd', 300, 420, 200, 100, 'etcd', { color: 'blue', geo: 'ellipse' })
  box('dc', 620, 150, 220, 80, 'Deployment controller', { color: 'violet' })
  box('rsc', 620, 260, 220, 80, 'ReplicaSet controller', { color: 'violet' })
  box('sched', 620, 430, 220, 90, 'Scheduler', { color: 'orange' })

  // API objects
  box('oDep', 1150, 100, 200, 70, 'Deployment', { color: 'grey', fill: 'none' })
  box('oRs', 1150, 220, 200, 70, 'ReplicaSet', { color: 'grey', fill: 'none' })
  box('oPod1', 1150, 340, 200, 70, 'Pod object 1', { color: 'grey', fill: 'none' })
  box('oPod2', 1150, 450, 200, 70, 'Pod object 2', { color: 'grey', fill: 'none' })

  // Workers
  for (const [n, dx] of [[1, 0], [2, 580]]) {
    box('kubelet' + n, 290 + dx, 700, 180, 80, 'kubelet', { color: 'green' })
    box('cr' + n, 290 + dx, 860, 180, 80, 'Container runtime', { color: 'green' })
    box('pod' + n, 530 + dx, 700, 220, 240, 'Pod ' + n, { top: true, color: 'light-green', fill: 'none' })
    box('app' + n, 555 + dx, 790, 170, 90, 'app container', { color: 'light-green', fill: 'solid' })
  }

  // Interactions
  arrow('kubectl', 'api', 'submit Deployment')
  arrow('api', 'etcd', 'read / write state', { both: true })
  arrow('dc', 'api', 'watch & write', { both: true, color: 'violet' })
  arrow('rsc', 'api', 'watch & write', { both: true, color: 'violet' })
  arrow('dc', 'oDep', 'watches', { dash: 'dashed', color: 'violet' })
  arrow('dc', 'oRs', 'creates', { color: 'violet' })
  arrow('rsc', 'oRs', 'watches', { dash: 'dashed', color: 'violet' })
  arrow('rsc', 'oPod1', 'creates', { color: 'violet' })
  arrow('rsc', 'oPod2', 'creates', { color: 'violet' })
  arrow('sched', 'api', 'watch unassigned Pods, record node', { both: true, color: 'orange' })
  arrow('kubelet1', 'api', 'watch Pods on node 1', { color: 'green' })
  arrow('kubelet2', 'api', 'watch Pods on node 2', { color: 'green' })
  arrow('kubelet1', 'cr1', 'start containers', { color: 'green' })
  arrow('kubelet2', 'cr2', 'start containers', { color: 'green' })
  arrow('cr1', 'app1', 'runs', { color: 'green' })
  arrow('cr2', 'app2', 'runs', { color: 'green' })
}
