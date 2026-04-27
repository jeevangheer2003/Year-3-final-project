/**
 * network.js — D3 force-directed researcher collaboration network
 * Used in two modes:
 *   compact: true  — small preview on the home page
 *   compact: false — full interactive version on network.html
 */

const NetworkViz = (() => {

  function init(selector, networkData, options = {}) {
    const container = document.querySelector(selector);
    if (!container) return;

    const compact = options.compact || false;
    const w = container.clientWidth || 800;
    // Height is either set via attribute/style or defaults to 520
    const h = parseInt(container.getAttribute('height') || container.style.height) || 520;

    container.setAttribute('viewBox', `0 0 ${w} ${h}`);

    const svg = d3.select(selector);
    svg.selectAll('*').remove(); // clear any previous render

    // Department colour: green = Applied AI & Robotics, purple = Applied Maths & Electronics, blue = Software Eng & Cybersecurity
    const deptColor = d => d.department.includes('AI') || d.department.includes('Robotic')
      ? '#2e8b57'
      : d.department.includes('Mathematics') || d.department.includes('Electronics')
      ? '#7b5ea7' : '#1a6fad';

    // Node radius scales with publication count (bigger = more published)
    const maxPubs = d3.max(networkData.nodes, d => d.pub_count) || 1;
    const radius = d => compact
      ? 6 + (d.pub_count / maxPubs) * 10   // smaller in compact mode
      : 8 + (d.pub_count / maxPubs) * 16;

    // Edge stroke width scales with how many topics are shared
    const maxWeight = d3.max(networkData.edges, e => e.weight) || 1;
    const strokeW = e => 0.8 + (e.weight / maxWeight) * 3;

    // Pre-build lookup so we can validate edges quickly
    const nodeById = new Map(networkData.nodes.map(n => [n.id, n]));
    const links = networkData.edges.map(e => ({
      ...e,
      sourceNode: nodeById.get(e.source),
      targetNode: nodeById.get(e.target)
    })).filter(e => e.sourceNode && e.targetNode); // skip any orphan edges

    // D3 force simulation - physics engine that positions nodes automatically
    const sim = d3.forceSimulation(networkData.nodes)
      // link force pulls connected nodes closer; distance shortens when weight is higher
      .force('link', d3.forceLink(links).id(d => d.id).distance(d => compact ? 80 : 100 - d.weight * 5))
      // charge pushes nodes apart so they don't overlap
      .force('charge', d3.forceManyBody().strength(compact ? -80 : -150))
      .force('center', d3.forceCenter(w / 2, h / 2))
      // collision force keeps node circles from overlapping each other
      .force('collide', d3.forceCollide(d => radius(d) + 4));

    const defs = svg.append('defs');

    // Draw edges first so they sit behind the nodes visually
    const linkGroup = svg.append('g').attr('class', 'links');
    const linkEls = linkGroup.selectAll('line')
      .data(links)
      .join('line')
      .attr('class', 'network-link')
      .attr('stroke-width', d => strokeW(d));

    // Draw nodes as groups (circle + optional label)
    const nodeGroup = svg.append('g').attr('class', 'nodes');
    const nodeEls = nodeGroup.selectAll('g')
      .data(networkData.nodes)
      .join('g')
      .attr('class', 'network-node')
      .call(d3.drag()
        .on('start', dragStart)
        .on('drag', dragged)
        .on('end', dragEnd));

    nodeEls.append('circle')
      .attr('r', d => radius(d))
      .attr('fill', d => deptColor(d))
      .attr('stroke', '#fff');

    // Only show surname labels in full mode - too cluttered in compact
    if (!compact) {
      nodeEls.append('text')
        .attr('dy', d => radius(d) + 12)
        .attr('text-anchor', 'middle')
        .text(d => d.name.split(' ').slice(-1)[0]);
    }

    const tooltip = document.getElementById('tooltip');

    nodeEls
      .on('mouseover', (event, d) => {
        // Find all nodes directly connected to the hovered node
        const connectedIds = new Set();
        links.forEach(l => {
          if (l.source.id === d.id) connectedIds.add(l.target.id);
          if (l.target.id === d.id) connectedIds.add(l.source.id);
        });

        // Dim everything that isn't directly connected
        nodeEls.classed('dimmed', n => n.id !== d.id && !connectedIds.has(n.id));
        nodeEls.filter(n => n.id === d.id).classed('highlighted', true);
        linkEls.classed('dimmed', l => l.source.id !== d.id && l.target.id !== d.id);

        if (tooltip) {
          tooltip.style.display = 'block';
          tooltip.innerHTML = `
            <strong>${d.honorific ? d.honorific + ' ' : ''}${d.name}</strong><br>
            ${d.role || d.department}<br>
            <span style="opacity:0.7">${d.pub_count} publications</span><br>
            <span style="opacity:0.7">${d.keywords.slice(0, 3).join(', ')}</span>
          `;
        }
      })
      .on('mousemove', event => {
        // Keep tooltip near the cursor as it moves
        if (tooltip) {
          tooltip.style.left = (event.clientX + 14) + 'px';
          tooltip.style.top  = (event.clientY - 10) + 'px';
        }
      })
      .on('mouseout', () => {
        // Remove all highlighting when mouse leaves a node
        nodeEls.classed('dimmed', false).classed('highlighted', false);
        linkEls.classed('dimmed', false);
        if (tooltip) tooltip.style.display = 'none';
      })
      .on('click', (event, d) => {
        window.location.href = `researcher.html?slug=${d.id}`;
      });

    // Every simulation tick updates the x/y positions of nodes and edges
    sim.on('tick', () => {
      linkEls
        .attr('x1', d => d.source.x)
        .attr('y1', d => d.source.y)
        .attr('x2', d => d.target.x)
        .attr('y2', d => d.target.y);
      // Clamp nodes inside the SVG so they don't escape off the edges
      nodeEls
        .attr('transform', d => `translate(${
          Math.max(radius(d), Math.min(w - radius(d), d.x))
        },${
          Math.max(radius(d), Math.min(h - radius(d), d.y))
        })`);
    });

    // Drag handlers - pin node position while dragging, release when done
    function dragStart(event, d) {
      if (!event.active) sim.alphaTarget(0.3).restart();
      d.fx = d.x; d.fy = d.y;
    }
    function dragged(event, d) { d.fx = event.x; d.fy = event.y; }
    function dragEnd(event, d) {
      if (!event.active) sim.alphaTarget(0);
      // Release the pin so the node can move freely again
      d.fx = null; d.fy = null;
    }

    // Only add zoom/pan in full mode - the home page preview doesn't need it
    if (!compact) {
      const zoom = d3.zoom()
        .scaleExtent([0.3, 4])
        .on('zoom', event => {
          linkGroup.attr('transform', event.transform);
          nodeGroup.attr('transform', event.transform);
        });
      svg.call(zoom);
    }

    return sim;
  }

  return { init };
})();
