// Decorative homepage artwork. No external imagery or project screenshots.
export function towers() {
  function tower(x, y, width, depth, rise) {
    return `<g transform="translate(${x} ${y})">
      <g transform="skewY(-${rise})">
        <rect width="${width}" height="460" fill="url(#glass)"/>
        <rect width="${width}" height="460" fill="url(#windows)"/>
      </g>
      <g transform="skewY(${rise - 5})">
        <rect x="-${depth}" width="${depth}" height="460" fill="url(#shadow)"/>
        <rect x="-${depth}" width="${depth}" height="460" fill="url(#windows)"/>
      </g>
      <path stroke="#c9f3ff" stroke-width="4" d="M0 0V460"/>
    </g>`
  }
  return `<svg viewBox="0 0 900 440" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
    <defs>
      <linearGradient id="sky" x2="0" y2="1"><stop stop-color="#459bf3"/><stop offset=".73" stop-color="#dfedfb"/></linearGradient>
      <linearGradient id="glass" x2=".8" y2=".6">
        <stop stop-color="#104676"/><stop offset=".27" stop-color="#55baff"/>
        <stop offset=".53" stop-color="#1575b7"/><stop offset=".82" stop-color="#06356a"/><stop offset="1" stop-color="#007cc6"/>
      </linearGradient>
      <linearGradient id="shadow" x2=".3" y2="1"><stop stop-color="#033562"/><stop offset=".6" stop-color="#0a234b"/><stop offset="1" stop-color="#1d86bb"/></linearGradient>
      <pattern id="windows" width="50" height="78" patternUnits="userSpaceOnUse">
        <path stroke="#031d3b" stroke-width="4" d="M1 0V78M26 0V78M0 0H50M0 39H50"/>
        <path stroke="#c1e9ff" stroke-width="1.5" d="M4 0V78M29 0V78M0 4H50M0 43H50"/>
        <path fill="#fff" opacity=".16" d="M6 6H24V37H6Z"/>
      </pattern>
    </defs>
    <rect width="900" height="440" fill="url(#sky)"/>
    <g transform="matrix(1 0 -.1 1 20 0)">
      ${tower(70, 258, 85, 120, 18)}${tower(810, 230, 160, 98, 20)}
      ${tower(482, 166, 208, 138, 24)}${tower(701, 245, 132, 114, 24)}
      ${tower(285, 138, 106, 146, 30)}
    </g></svg>`
}

export function laptop() {
  const colors = ['#fc8eff','#6cddeb','#c5b7fe','#ffdf91']
  const lines = Array.from({length: 15}, (_, i) =>
    `<path d="M${56 + (i % 4) * 16} ${40 + i * 15}h${23 + (i % 3) * 16}m8 0h${82 + (i % 5) * 24}" stroke="${colors[i % 4]}" stroke-width="6"/>`)
  return `<svg viewBox="0 0 900 440" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
    <defs>
      <radialGradient id="glow"><stop stop-color="#ea7dff"/><stop offset=".6" stop-color="#631ad3"/><stop offset="1" stop-color="#160640"/></radialGradient>
      <linearGradient id="case"><stop stop-color="#252579"/><stop offset=".7" stop-color="#b5a2ff"/><stop offset="1" stop-color="#7543dd"/></linearGradient>
    </defs>
    <rect width="900" height="440" fill="url(#glow)"/>
    <g transform="translate(360 15) rotate(6) skewX(-6)">
      <rect width="495" height="288" rx="16" fill="#110e29" stroke="#b264f7" stroke-width="6"/>
      <rect x="14" y="14" width="468" height="260" fill="#251448"/>
      ${lines.join('')}
      <path fill="#49257e" d="M340 14h142v260H340Z"/>
      <g transform="translate(334 15) scale(.42 .8)">${lines.join('')}</g>
      <path d="M0 288h496l-160 72h-548Z" fill="url(#case)"/>
      <path d="M20 295h415l-100 39H-90Z" fill="#180e3a"/>
      <path d="M-212 360h548l160-72v10l-160 75h-525Z" fill="#733ac7"/>
    </g></svg>`
}
