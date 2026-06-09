import { useEffect, useRef } from 'react';

interface Node {
  x: number;
  y: number;
  baseX: number;
  baseY: number;
  vx: number;
  vy: number;
  size: number;
  alpha: number;
  pulseSpeed: number;
  pulseOffset: number;
}

export default function Background() {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let animId: number;
    const mouse = { x: -1000, y: -1000 };
    const nodes: Node[] = [];

    const resize = () => {
      const dpr = window.devicePixelRatio || 1;
      canvas.width = window.innerWidth * dpr;
      canvas.height = window.innerHeight * dpr;
      ctx.scale(dpr, dpr);
      canvas.style.width = window.innerWidth + 'px';
      canvas.style.height = window.innerHeight + 'px';
      initNodes();
    };

    const initNodes = () => {
      nodes.length = 0;
      const w = window.innerWidth;
      const h = window.innerHeight;
      const spacing = Math.max(80, Math.min(w, h) / 8);
      const cols = Math.ceil(w / spacing) + 1;
      const rows = Math.ceil(h / spacing) + 1;

      for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
          const x = c * spacing + (Math.random() - 0.5) * spacing * 0.3;
          const y = r * spacing + (Math.random() - 0.5) * spacing * 0.3;
          nodes.push({
            x, y,
            baseX: x,
            baseY: y,
            vx: 0,
            vy: 0,
            size: Math.random() * 1.2 + 0.3,
            alpha: Math.random() * 0.15 + 0.03,
            pulseSpeed: Math.random() * 0.001 + 0.0005,
            pulseOffset: Math.random() * Math.PI * 2,
          });
        }
      }
    };

    resize();
    window.addEventListener('resize', resize);

    const onMouseMove = (e: MouseEvent) => {
      mouse.x = e.clientX;
      mouse.y = e.clientY;
    };
    window.addEventListener('mousemove', onMouseMove);

    const time = { t: 0 };

    const animate = () => {
      const w = window.innerWidth;
      const h = window.innerHeight;
      time.t += 0.016;

      ctx.clearRect(0, 0, w, h);

      // Draw subtle gradient mesh
      const gradient = ctx.createRadialGradient(w * 0.5, h * 0.3, 0, w * 0.5, h * 0.5, w * 0.8);
      gradient.addColorStop(0, 'rgba(212, 175, 55, 0.015)');
      gradient.addColorStop(0.4, 'rgba(59, 130, 246, 0.008)');
      gradient.addColorStop(1, 'transparent');
      ctx.fillStyle = gradient;
      ctx.fillRect(0, 0, w, h);

      // Second ambient glow
      const glow2 = ctx.createRadialGradient(w * 0.8, h * 0.8, 0, w * 0.8, h * 0.8, w * 0.5);
      glow2.addColorStop(0, 'rgba(34, 197, 94, 0.01)');
      glow2.addColorStop(1, 'transparent');
      ctx.fillStyle = glow2;
      ctx.fillRect(0, 0, w, h);

      // Draw connections between nearby nodes
      const maxDist = 120;
      ctx.strokeStyle = 'rgba(255, 255, 255, 0.015)';
      ctx.lineWidth = 0.5;

      for (let i = 0; i < nodes.length; i++) {
        const n1 = nodes[i];

        // Mouse influence
        const dx = mouse.x - n1.x;
        const dy = mouse.y - n1.y;
        const dist = Math.sqrt(dx * dx + dy * dy);
        if (dist < 200) {
          const force = (200 - dist) / 200;
          n1.vx -= (dx / dist) * force * 0.3;
          n1.vy -= (dy / dist) * force * 0.3;
        }

        // Return to base position
        n1.vx += (n1.baseX - n1.x) * 0.02;
        n1.vy += (n1.baseY - n1.y) * 0.02;

        n1.vx *= 0.92;
        n1.vy *= 0.92;
        n1.x += n1.vx;
        n1.y += n1.vy;

        // Pulse alpha
        const pulsedAlpha = n1.alpha + Math.sin(time.t * n1.pulseSpeed * 60 + n1.pulseOffset) * n1.alpha * 0.5;

        // Draw connections (limit per node for performance)
        let connections = 0;
        for (let j = i + 1; j < nodes.length && connections < 3; j++) {
          const n2 = nodes[j];
          const cdx = n2.x - n1.x;
          const cdy = n2.y - n1.y;
          const cdist = Math.sqrt(cdx * cdx + cdy * cdy);
          if (cdist < maxDist) {
            const opacity = (1 - cdist / maxDist) * 0.04;
            ctx.strokeStyle = `rgba(212, 175, 55, ${opacity})`;
            ctx.beginPath();
            ctx.moveTo(n1.x, n1.y);
            ctx.lineTo(n2.x, n2.y);
            ctx.stroke();
            connections++;
          }
        }

        // Draw node
        const isGold = (i % 7 === 0);
        ctx.beginPath();
        ctx.arc(n1.x, n1.y, n1.size, 0, Math.PI * 2);
        if (isGold) {
          ctx.fillStyle = `rgba(212, 175, 55, ${pulsedAlpha + 0.1})`;
          ctx.shadowColor = 'rgba(212, 175, 55, 0.3)';
          ctx.shadowBlur = 4;
        } else {
          ctx.fillStyle = `rgba(255, 255, 255, ${pulsedAlpha})`;
          ctx.shadowColor = 'transparent';
          ctx.shadowBlur = 0;
        }
        ctx.fill();
        ctx.shadowBlur = 0;
      }

      animId = requestAnimationFrame(animate);
    };

    animate();

    return () => {
      cancelAnimationFrame(animId);
      window.removeEventListener('resize', resize);
      window.removeEventListener('mousemove', onMouseMove);
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      className="fixed inset-0 pointer-events-none z-0"
      aria-hidden="true"
    />
  );
}