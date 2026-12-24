import { Canvas, advance, useFrame, useThree } from '@react-three/fiber';
import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react';
import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import type { SceneProps } from './FlatScene';
import { buildSeats, createFrameGate, isLit, type CameraShot } from './stageModel';
import { prefersReducedMotion } from './useStage3D';

/*
 * 3B meclis salonu: yarım daire sıralar, iki kürsü ve hakem masası. Geometri kodla kurulur,
 * dışarıdan model ya da yazı tipi yüklenmez. Sahne yalnızca görseldir (aria-hidden); konuşma,
 * metrikler ve seçimler sahnenin üstündeki HTML katmanlarındadır.
 *
 * Koordinatlar metre gibidir: x sağa, y yukarı, z kameraya doğru. Salonun merkezi (0, 0, HALL_Z).
 */
const HALL_Z = -1;
const ELLIPSE = 0.8;
const ROW_R0 = 5.8;
const ROW_STEP = 0.85;
const ROW_RISE = 0.42;
const ROWS = 8;
const SEAT_GAP = 0.62;
/** Sıra masasının yüksekliği (basamaktan). */
const DESK_H = 0.6;
const WALL_R = 13.6;
const PODIUM_X = 4.3;
const PODIUM_Z = 2.6;
const JUDGE_Z = 0.2;

const rowRadius = (row: number) => ROW_R0 + row * ROW_STEP;

/** Hareketli sahne saniyede en fazla bu kadar kare çizer; 144–240 Hz ekranlar daha fazlasını istemez. */
const MAX_FPS = 60;
/** Tuvalin piksel bütçesi (1920 × 1080): yüksek DPI ya da büyük ekranda çözünürlük buna iner. */
const PIXEL_BUDGET = 1920 * 1080;

/** Piksel oranı: cihazınki (en çok 1,5), tuval bütçeyi aşıyorsa bütçeye sığan oran; 0,75'ten aşağı inmez. */
function budgetDpr(width: number, height: number) {
  const device = Math.min(window.devicePixelRatio || 1, 1.5);
  const fit = Math.sqrt(PIXEL_BUDGET / Math.max(1, width * height));
  return Math.max(0.75, Math.min(device, fit));
}

interface Pose {
  pos: [number, number, number];
  look: [number, number, number];
}

/** Kamera planları. Bakılan nokta konuşanın biraz altında: alttaki metin paneli yüzü örtmez. */
const POSES: Record<CameraShot, Pose> = {
  wide: { pos: [0, 6.2, 16.5], look: [0, 1.6, -1] },
  player: { pos: [-1.2, 3.4, 9.2], look: [-PODIUM_X, 1.3, PODIUM_Z] },
  opponent: { pos: [1.2, 3.4, 9.2], look: [PODIUM_X, 1.3, PODIUM_Z] },
  judge: { pos: [0, 4.2, 8.8], look: [0, 1.9, JUDGE_Z] },
  // Oturum girişi: kubbenin altından başlar, salonun üstünden süzülür, iki kanadı dolaşır.
  dome: { pos: [0, 14, 6], look: [0, 1.5, -4] },
  sweep: { pos: [6, 5.2, 11], look: [-1.5, 2.2, -3] },
  left: { pos: [-1.5, 3.8, 7.5], look: [-7, 2.4, -3] },
  right: { pos: [1.5, 3.8, 7.5], look: [7, 2.4, -3] },
};

interface Palette {
  gold: THREE.Color;
  goldLight: THREE.Color;
  burgundy: THREE.Color;
  wine: THREE.Color;
  espresso: THREE.Color;
  walnut: THREE.Color;
  cream: THREE.Color;
  ivory: THREE.Color;
}

/** Renkler tek kaynaktan, CSS değişkenlerinden okunur. */
function readPalette(): Palette {
  const style = getComputedStyle(document.documentElement);
  const color = (name: string, fallback: string) =>
    new THREE.Color(style.getPropertyValue(name).trim() || fallback);
  return {
    gold: color('--gold', '#b59a68'),
    goldLight: color('--gold-light', '#cdb68a'),
    burgundy: color('--burgundy', '#581d2d'),
    wine: color('--wine', '#722b3c'),
    espresso: color('--espresso', '#35231f'),
    walnut: color('--walnut', '#5a3a2e'),
    cream: color('--cream', '#e9dfcf'),
    ivory: color('--ivory', '#f4efe5'),
  };
}

export default function HallScene3D({
  shot,
  fills,
  speaking,
  paused = false,
  cinematic = false,
  still = false,
  focus = null,
}: SceneProps) {
  const palette = useMemo(readPalette, []);
  const reduced = useMemo(prefersReducedMotion, []);
  // Piksel oranının tek sahibi: Canvas her yeniden çizimde dpr'ını uygular, PixelBudget bunu günceller.
  const [dpr, setDpr] = useState(() => budgetDpr(window.innerWidth, window.innerHeight));

  return (
    <div className="dstage__scene dstage__scene--3d" aria-hidden="true">
      {/* Az hareket isteniyorsa yalnızca değişince çizilir; yoksa FrameCap en fazla MAX_FPS ile çizer.
          Kenar yumuşatma (MSAA) açık: kapalıyken minder ve altın kenarlar tırtıklı, kamera salınırken
          titrer; ~1080p'de maliyeti kare başına yaklaşık %17. */}
      <Canvas
        dpr={dpr}
        frameloop={reduced ? (paused ? 'never' : 'demand') : 'never'}
        camera={{ fov: 38, near: 0.1, far: 80, position: POSES[shot].pos }}
        gl={{ antialias: true, powerPreference: 'low-power' }}
      >
        {!reduced && <FrameCap paused={paused} />}
        <PixelBudget onChange={setDpr} />
        <color attach="background" args={[palette.espresso.clone().multiplyScalar(0.55)]} />
        <fog attach="fog" args={[palette.espresso.clone().multiplyScalar(0.55), 18, 40]} />
        <SceneLights dimmed={focus !== null} reduced={reduced} />

        <Hall palette={palette} />
        <Seats palette={palette} fills={fills} reduced={reduced} />

        <Podium
          palette={palette}
          x={-PODIUM_X}
          label="Siz"
          kind="player"
          active={shot === 'player'}
          leaning={focus === 'player'}
          listening={speaking || focus === 'opponent'}
          reduced={reduced}
        />
        <Podium
          palette={palette}
          x={PODIUM_X}
          label="YZ"
          kind="opponent"
          active={shot === 'opponent'}
          speaking={speaking}
          leaning={speaking || focus === 'opponent'}
          listening={focus === 'player'}
          reduced={reduced}
        />
        <JudgeBench palette={palette} active={shot === 'judge'} reduced={reduced} />

        <Spot
          palette={palette}
          x={-PODIUM_X}
          z={PODIUM_Z}
          on={shot === 'player' || focus === 'player'}
          strong={focus === 'player'}
          reduced={reduced}
        />
        <Spot
          palette={palette}
          x={PODIUM_X}
          z={PODIUM_Z}
          on={shot === 'opponent' || focus === 'opponent'}
          strong={focus === 'opponent'}
          reduced={reduced}
        />
        <Spot palette={palette} x={0} z={JUDGE_Z} on={shot === 'judge'} reduced={reduced} />

        <CameraRig shot={shot} reduced={reduced} cinematic={cinematic} still={still} />
      </Canvas>
    </div>
  );
}

/**
 * Hareketli sahnenin saati: ekran her tazelendiğinde değil, en fazla MAX_FPS kez çizer
 * (frameloop "never" + advance). 60 Hz ekranda her kare, 240 Hz ekranda her dördüncü kare çizilir.
 * Zaman kendi sayacından gelir, adımı 0,25 sn ile sınırlıdır: çekmece kapanınca ya da sekmeye
 * dönülünce geçişler atlamaz; çok yavaş bir makinede (4 kare/sn altı) sahne yavaşlar ama sıçramaz.
 * Saatin kendiliğinden başlaması kapatılır; yoksa useFrame içindeki getElapsedTime() gerçek saate
 * geçer ve advance'in verdiği zamanla karışırdı.
 */
function FrameCap({ paused }: { paused: boolean }) {
  const clock = useThree((s) => s.clock);
  const pausedRef = useRef(paused);
  pausedRef.current = paused;

  // Bileşenlerin useEffect'lerinden (ör. Seats saati okur) önce çalışsın diye layout effect.
  useLayoutEffect(() => {
    clock.autoStart = false;
    clock.stop();
    clock.elapsedTime = 0;
    const gate = createFrameGate(MAX_FPS);
    let raf = 0;
    let previous = performance.now();
    let time = 0;
    const tick = (now: number) => {
      raf = requestAnimationFrame(tick);
      if (!gate(now)) return;
      if (pausedRef.current) {
        previous = now;
        return;
      }
      time += Math.min((now - previous) / 1000, 0.25);
      previous = now;
      advance(time);
    };
    raf = requestAnimationFrame(tick);
    return () => {
      cancelAnimationFrame(raf);
      clock.autoStart = true;
    };
  }, [clock]);

  return null;
}

/** Tuval boyutu değişince bütçeye uyan piksel oranını bildirir (değer HallScene3D'de tutulur). */
function PixelBudget({ onChange }: { onChange: (dpr: number) => void }) {
  const width = useThree((s) => s.size.width);
  const height = useThree((s) => s.size.height);
  useEffect(() => onChange(budgetDpr(width, height)), [width, height, onChange]);
  return null;
}

/** Zemin, basamaklı sıralar, arka duvar, sütunlar ve kemer. */
function Hall({ palette }: { palette: Palette }) {
  const columns = useMemo(
    () =>
      Array.from({ length: 11 }, (_, i) => {
        const phi = Math.PI * (0.04 + (0.92 * i) / 10);
        return [Math.cos(phi) * (WALL_R - 0.7), HALL_Z - Math.sin(phi) * (WALL_R - 0.7) * ELLIPSE] as const;
      }),
    [],
  );
  const riser = palette.burgundy.clone().lerp(palette.espresso, 0.45);
  const tread = palette.walnut.clone().lerp(palette.espresso, 0.25);
  const stone = palette.gold.clone().lerp(palette.cream, 0.25);
  const deskTop = palette.walnut.clone().lerp(new THREE.Color('#8a5f40'), 0.35);
  const deskFront = palette.walnut.clone().lerp(palette.espresso, 0.35);

  return (
    <group>
      <mesh rotation-x={-Math.PI / 2} position={[0, 0, 2]}>
        <circleGeometry args={[34, 64]} />
        <meshStandardMaterial color={palette.espresso} roughness={0.95} />
      </mesh>
      {/* Hakem makamına uzanan halı yol: altın kenar şeritli. */}
      <mesh rotation-x={-Math.PI / 2} position={[0, 0.006, 6.9]}>
        <planeGeometry args={[2.6, 10.4]} />
        <meshStandardMaterial color={palette.burgundy.clone().lerp(palette.wine, 0.3)} roughness={0.9} />
      </mesh>
      {[-1.3, 1.3].map((x) => (
        <mesh key={x} rotation-x={-Math.PI / 2} position={[x, 0.008, 6.9]}>
          <planeGeometry args={[0.08, 10.4]} />
          <meshStandardMaterial color={palette.gold} metalness={0.5} roughness={0.4} />
        </mesh>
      ))}

      <group position={[0, 0, HALL_Z]} scale={[1, 1, ELLIPSE]}>
        {Array.from({ length: ROWS }, (_, row) => {
          const r = rowRadius(row);
          return (
            <group key={row}>
              <mesh rotation-x={-Math.PI / 2} position={[0, (row + 1) * ROW_RISE, 0]}>
                <ringGeometry args={[r - ROW_STEP / 2, r + ROW_STEP / 2, 72, 1, 0, Math.PI]} />
                <meshStandardMaterial color={tread} roughness={0.8} side={THREE.DoubleSide} />
              </mesh>
              <mesh position={[0, (row + 0.5) * ROW_RISE, 0]}>
                <cylinderGeometry
                  args={[r - ROW_STEP / 2, r - ROW_STEP / 2, ROW_RISE, 72, 1, true, Math.PI / 2, Math.PI]}
                />
                <meshStandardMaterial color={riser} roughness={0.9} side={THREE.DoubleSide} />
              </mesh>
              {/* Sıra masası: koltukların önünde kavisli ahşap, altın kenarlı. */}
              <mesh rotation-x={-Math.PI / 2} position={[0, (row + 1) * ROW_RISE + DESK_H, 0]}>
                <ringGeometry args={[r - 0.42, r - 0.18, 72, 1, 0.05, Math.PI - 0.1]} />
                <meshStandardMaterial color={deskTop} roughness={0.5} side={THREE.DoubleSide} />
              </mesh>
              <mesh rotation-x={-Math.PI / 2} position={[0, (row + 1) * ROW_RISE + DESK_H + 0.004, 0]}>
                <ringGeometry args={[r - 0.45, r - 0.42, 72, 1, 0.05, Math.PI - 0.1]} />
                <meshStandardMaterial color={palette.gold} metalness={0.55} roughness={0.35} side={THREE.DoubleSide} />
              </mesh>
              <mesh position={[0, (row + 1) * ROW_RISE + DESK_H / 2, 0]}>
                <cylinderGeometry
                  args={[r - 0.42, r - 0.42, DESK_H, 72, 1, true, Math.PI / 2 + 0.05, Math.PI - 0.1]}
                />
                <meshStandardMaterial color={deskFront} roughness={0.6} side={THREE.DoubleSide} />
              </mesh>
            </group>
          );
        })}
        {/* Arka duvar ve üstündeki altın korniş. */}
        <mesh position={[0, 5, 0]}>
          <cylinderGeometry args={[WALL_R, WALL_R, 10, 72, 1, true, Math.PI / 2, Math.PI]} />
          <meshStandardMaterial color={palette.burgundy} roughness={0.9} side={THREE.BackSide} />
        </mesh>
        <mesh position={[0, 7.4, 0]} rotation-x={-Math.PI / 2}>
          <torusGeometry args={[WALL_R - 0.25, 0.16, 8, 96, Math.PI]} />
          <meshStandardMaterial color={palette.gold} metalness={0.6} roughness={0.35} />
        </mesh>
      </group>

      {columns.map(([x, z], i) => (
        <group key={i} position={[x, 0, z]}>
          <mesh position={[0, 3.7, 0]}>
            <cylinderGeometry args={[0.26, 0.32, 7.4, 20]} />
            <meshStandardMaterial color={stone} roughness={0.55} />
          </mesh>
          <mesh position={[0, 7.45, 0]}>
            <boxGeometry args={[0.85, 0.22, 0.85]} />
            <meshStandardMaterial color={palette.gold} metalness={0.4} roughness={0.4} />
          </mesh>
        </group>
      ))}

      <Curtains palette={palette} />
      <Sconces columns={columns} />

      {/* Başkanlık kemeri: arka duvarın ortasında iki altın yay. */}
      <group position={[0, 5.6, HALL_Z - WALL_R * ELLIPSE + 0.4]}>
        <mesh>
          <torusGeometry args={[2.7, 0.11, 10, 64, Math.PI]} />
          <meshStandardMaterial
            color={palette.gold}
            metalness={0.6}
            roughness={0.35}
            emissive={palette.gold}
            emissiveIntensity={0.15}
          />
        </mesh>
        <mesh>
          <torusGeometry args={[2.25, 0.05, 8, 64, Math.PI]} />
          <meshStandardMaterial color={palette.goldLight} metalness={0.5} roughness={0.4} />
        </mesh>
        <mesh position={[0, -0.1, 0]}>
          <boxGeometry args={[6.2, 0.2, 0.3]} />
          <meshStandardMaterial color={palette.gold} metalness={0.5} roughness={0.4} />
        </mesh>
      </group>
    </group>
  );
}

/** Kadife perde: dikey kıvrımlı bir düzlem; sütun aralarına asılır. */
const CURTAIN = (() => {
  const g = new THREE.PlaneGeometry(3.0, 6.4, 60, 1);
  const pos = g.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    pos.setZ(i, Math.sin((x / 3.0) * Math.PI * 2 * 4) * 0.12);
  }
  g.computeVertexNormals();
  return g;
})();

/** Arka duvarda sütun aralarına asılı kadife perdeler (salona dönük). */
function Curtains({ palette }: { palette: Palette }) {
  const velvet = useMemo(() => palette.burgundy.clone().lerp(palette.wine, 0.35), [palette]);
  const panels = useMemo(() => {
    const dummy = new THREE.Object3D();
    const radius = WALL_R - 0.45;
    return Array.from({ length: 10 }, (_, i) => {
      const phi = Math.PI * (0.04 + (0.92 * (i + 0.5)) / 10);
      dummy.position.set(Math.cos(phi) * radius, 3.6, HALL_Z - Math.sin(phi) * radius * ELLIPSE);
      dummy.lookAt(0, 3.6, HALL_Z);
      return { position: dummy.position.clone(), quaternion: dummy.quaternion.clone() };
    });
  }, []);
  return (
    <group>
      {panels.map((panel, i) => (
        <mesh key={i} position={panel.position} quaternion={panel.quaternion} geometry={CURTAIN} dispose={null}>
          <meshStandardMaterial color={velvet} roughness={0.95} side={THREE.DoubleSide} />
        </mesh>
      ))}
    </group>
  );
}

/** Sütunlarda sıcak duvar lambaları: altın kol, ışıyan ampul ve yumuşak hale; üç gerçek ışık duvarı aydınlatır. */
function Sconces({ columns }: { columns: readonly (readonly [number, number])[] }) {
  const halo = useMemo(() => {
    const canvas = document.createElement('canvas');
    canvas.width = canvas.height = 64;
    const ctx = canvas.getContext('2d');
    if (ctx) {
      const g = ctx.createRadialGradient(32, 32, 0, 32, 32, 32);
      g.addColorStop(0, 'rgba(255, 220, 160, 1)');
      g.addColorStop(0.35, 'rgba(255, 200, 130, 0.45)');
      g.addColorStop(1, 'rgba(255, 190, 120, 0)');
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, 64, 64);
    }
    const t = new THREE.CanvasTexture(canvas);
    t.colorSpace = THREE.SRGBColorSpace;
    return t;
  }, []);
  useEffect(() => () => halo.dispose(), [halo]);

  // Lamba sütunun salona bakan yüzünde.
  const lamps = columns.map(([x, z]) => {
    const toCenter = new THREE.Vector2(-x, HALL_Z - z).normalize();
    return [x + toCenter.x * 0.36, z + toCenter.y * 0.36] as const;
  });

  return (
    <group>
      {lamps.map(([x, z], i) => (
        <group key={i} position={[x, 4.6, z]}>
          <mesh>
            <boxGeometry args={[0.1, 0.1, 0.1]} />
            <meshStandardMaterial color="#b59a68" metalness={0.6} roughness={0.35} />
          </mesh>
          <mesh position={[0, 0.14, 0]}>
            <sphereGeometry args={[0.09, 16, 12]} />
            <meshStandardMaterial color="#fff2d6" emissive="#ffd59a" emissiveIntensity={2.2} />
          </mesh>
          <sprite position={[0, 0.14, 0]} scale={[1.1, 1.1, 1.1]}>
            <spriteMaterial map={halo} transparent depthWrite={false} blending={THREE.AdditiveBlending} />
          </sprite>
        </group>
      ))}
      {[0.25, 0.5, 0.75].map((share) => {
        const phi = Math.PI * share;
        const radius = WALL_R - 2.2;
        return (
          <pointLight
            key={share}
            position={[Math.cos(phi) * radius, 4.8, HALL_Z - Math.sin(phi) * radius * ELLIPSE]}
            color="#ffcf8a"
            intensity={7}
            distance={10}
            decay={2}
          />
        );
      })}
    </group>
  );
}

/** Üye koltuğu (deri oturak ve yüksek arkalık) ve arkalığın ön yüzündeki minder; minder metrikle ışır. */
const CHAIR = (() => {
  const seat = new THREE.BoxGeometry(0.46, 0.09, 0.42).translate(0, 0.36, 0.02);
  const back = new THREE.BoxGeometry(0.46, 0.82, 0.08).translate(0, 0.73, -0.2);
  const merged = mergeGeometries([seat, back]);
  seat.dispose();
  back.dispose();
  return merged;
})();
const CUSHION = new THREE.BoxGeometry(0.36, 0.46, 0.03).translate(0, 0.84, -0.155);

const SEAT_DIM = new THREE.Color('#3b2620');

/**
 * Sıralardaki koltuklar iki InstancedMesh: deri koltuklar ve arkalıklarındaki minderler. Her sektörde
 * minderi yanan koltuk oranı o metriğin değerini izler; değer değişince sektör içinde sırayla yanar
 * ya da söner. Minder masanın üstünde kalır: ışık sıraların arasından da okunur.
 */
function Seats({ palette, fills, reduced }: { palette: Palette; fills: number[]; reduced: boolean }) {
  const meshRef = useRef<THREE.InstancedMesh>(null);
  const chairsRef = useRef<THREE.InstancedMesh>(null);
  const leather = useMemo(
    () => new THREE.MeshStandardMaterial({ color: palette.burgundy.clone().lerp(palette.espresso, 0.35), roughness: 0.5 }),
    [palette],
  );
  useEffect(() => () => leather.dispose(), [leather]);
  const seats = useMemo(
    () =>
      buildSeats(
        Array.from({ length: ROWS }, (_, row) => Math.round((Math.PI * rowRadius(row)) / SEAT_GAP)),
        Math.max(fills.length, 1),
      ),
    [fills.length],
  );
  const state = useMemo(
    () => ({ value: new Float32Array(seats.length), target: new Float32Array(seats.length), since: 0 }),
    [seats],
  );
  // Yanan minder koyu altın: kâğıt gibi soluk değil, salonun sıcak ışığıyla uyumlu.
  const lit = useMemo(() => palette.gold.clone().lerp(new THREE.Color('#e0a84a'), 0.35), [palette]);
  const material = useMemo(() => {
    const m = new THREE.MeshStandardMaterial({ roughness: 0.55, emissive: new THREE.Color(0.38, 0.38, 0.38) });
    // Işıma koltuğun kendi rengiyle çarpılır: yalnızca yanan (altın) koltuklar parlar.
    m.onBeforeCompile = (shader) => {
      shader.fragmentShader = shader.fragmentShader.replace(
        'vec3 totalEmissiveRadiance = emissive;',
        'vec3 totalEmissiveRadiance = emissive * vColor.rgb;',
      );
    };
    return m;
  }, []);
  const invalidate = useThree((s) => s.invalidate);
  const clock = useThree((s) => s.clock);

  useLayoutEffect(() => {
    const mesh = meshRef.current;
    const chairs = chairsRef.current;
    if (!mesh || !chairs) return;
    const dummy = new THREE.Object3D();
    seats.forEach((seat, i) => {
      // Koltuk, masanın arkasında basamağın üstünde; salonun önüne döner.
      const r = rowRadius(seat.row) + 0.1;
      const phi = Math.PI - 0.07 - seat.t * (Math.PI - 0.14);
      const x = Math.cos(phi) * r;
      const z = HALL_Z - Math.sin(phi) * r * ELLIPSE;
      dummy.position.set(x, (seat.row + 1) * ROW_RISE, z);
      dummy.lookAt(0, dummy.position.y, HALL_Z + 2);
      dummy.updateMatrix();
      chairs.setMatrixAt(i, dummy.matrix);
      mesh.setMatrixAt(i, dummy.matrix);
      mesh.setColorAt(i, SEAT_DIM);
    });
    chairs.instanceMatrix.needsUpdate = true;
    mesh.instanceMatrix.needsUpdate = true;
    if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
  }, [seats]);

  useEffect(() => {
    seats.forEach((seat, i) => (state.target[i] = isLit(seat, fills) ? 1 : 0));
    state.since = clock.getElapsedTime();
    invalidate();
  }, [seats, fills, state, clock, invalidate]);

  useEffect(() => () => material.dispose(), [material]);

  const color = useMemo(() => new THREE.Color(), []);
  useFrame((frame, delta) => {
    const mesh = meshRef.current;
    if (!mesh) return;
    const elapsed = frame.clock.getElapsedTime() - state.since;
    let moving = false;
    for (let i = 0; i < seats.length; i++) {
      const target = state.target[i];
      let value = state.value[i];
      if (value === target) continue;
      if (reduced) value = target;
      else if (elapsed > seats[i].rank * 0.9) {
        const step = delta * 2.5;
        value = target > value ? Math.min(target, value + step) : Math.max(target, value - step);
      }
      state.value[i] = value;
      mesh.setColorAt(i, color.copy(SEAT_DIM).lerp(lit, value));
      moving = true;
    }
    if (moving) {
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
      frame.invalidate();
    }
  });

  return (
    <group key={seats.length}>
      <instancedMesh ref={chairsRef} args={[CHAIR, leather, seats.length]} dispose={null} />
      <instancedMesh ref={meshRef} args={[CUSHION, material, seats.length]} dispose={null} />
    </group>
  );
}

/** Kürsü önündeki ad plakası: tuvale çizilen yazı, doku olarak. */
function useLabelTexture(text: string, background: string, foreground: string, border: string) {
  const texture = useMemo(() => {
    const canvas = document.createElement('canvas');
    canvas.width = 512;
    canvas.height = 176;
    const t = new THREE.CanvasTexture(canvas);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 4;
    return t;
  }, []);

  useEffect(() => {
    const draw = () => {
      const canvas = texture.image as HTMLCanvasElement;
      const ctx = canvas.getContext('2d');
      if (!ctx) return;
      ctx.fillStyle = background;
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.strokeStyle = border;
      ctx.lineWidth = 10;
      ctx.strokeRect(5, 5, canvas.width - 10, canvas.height - 10);
      ctx.fillStyle = foreground;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.font = '600 92px "Playfair Display", Georgia, serif';
      ctx.fillText(text, canvas.width / 2, canvas.height / 2 + 6);
      texture.needsUpdate = true;
    };
    draw();
    // Yazı tipi sonradan yüklenirse plaka yeniden çizilir.
    void document.fonts?.ready.then(draw);
  }, [texture, text, background, foreground, border]);

  useEffect(() => () => texture.dispose(), [texture]);
  return texture;
}

/** Bir değeri hedefine yumuşakça yaklaştırır; az hareket isteniyorsa hemen atlar. */
function approach(current: number, target: number, delta: number, reduced: boolean, speed = 3) {
  if (reduced) return target;
  return current + (target - current) * (1 - Math.exp(-delta * speed));
}

function Podium({
  palette,
  x,
  label,
  kind,
  active,
  speaking = false,
  leaning = false,
  listening = false,
  reduced,
}: {
  palette: Palette;
  x: number;
  label: string;
  kind: 'player' | 'opponent';
  active: boolean;
  /** Bu konuşmacının sözü yazılıyor (rakip yanıt verirken): büst hafifçe ışır. */
  speaking?: boolean;
  /** Söz bu konuşmacıda: büst kürsüye doğru hafifçe eğilir. */
  leaning?: boolean;
  /** Karşı taraf konuşurken başını ona çevirir. */
  listening?: boolean;
  reduced: boolean;
}) {
  const plate = useLabelTexture(
    label,
    kind === 'player' ? '#722b3c' : '#e9dfcf',
    kind === 'player' ? '#f4efe5' : '#5a3a2e',
    kind === 'player' ? '#b59a68' : '#c8b89d',
  );

  // Oyuncu bordo, yapay zekâ rakibi koyu ceviz ceketli (renk bir kez hesaplanır: doku yeniden çizilmez).
  const jacketColor = useMemo(
    () => (kind === 'player' ? palette.wine : palette.walnut.clone().lerp(palette.espresso, 0.35)),
    [kind, palette],
  );

  // Kürsüler salonun ortasına, hafifçe içe döner.
  return (
    <group position={[x, 0, PODIUM_Z]} rotation-y={-Math.sign(x) * 0.32}>
      <mesh position={[0, 0.62, 0]}>
        <boxGeometry args={[2.0, 1.24, 1.0]} />
        <meshStandardMaterial color={palette.walnut} roughness={0.55} />
      </mesh>
      <mesh position={[0, 1.27, 0.04]} rotation-x={0.12}>
        <boxGeometry args={[2.25, 0.09, 1.2]} />
        <meshStandardMaterial color={palette.gold} metalness={0.55} roughness={0.35} />
      </mesh>
      <mesh position={[0, 0.06, 0]}>
        <boxGeometry args={[2.3, 0.12, 1.25]} />
        <meshStandardMaterial color={palette.gold} metalness={0.4} roughness={0.5} />
      </mesh>
      <mesh position={[0, 0.78, 0.505]}>
        <planeGeometry args={[1.1, 0.38]} />
        <meshStandardMaterial
          map={plate}
          roughness={0.6}
          emissive="#ffffff"
          emissiveMap={plate}
          emissiveIntensity={0.25}
        />
      </mesh>
      <MemberBust
        palette={palette}
        jacketColor={jacketColor}
        tieColor={kind === 'player' ? palette.gold : palette.wine}
        active={active}
        leaning={leaning}
        listening={listening}
        listenTurn={kind === 'player' ? 0.55 : -0.55}
        speaking={speaking}
        reduced={reduced}
      />
    </group>
  );
}

/**
 * Milletvekili: yüzsüz, köşeli bir büst (ceket, omuzlar, gömlek yakası). Gerçek bir kişiye benzemez;
 * oyuncu kendini koyabilir. Oyuncu bordo, yapay zekâ rakibi ceviz ceketlidir. Nefes alır, söz
 * kendisindeyken kürsüye eğilir, karşı tarafı dinlerken başını ona çevirir; konuşurken hafifçe ışır.
 */
function MemberBust({
  palette,
  jacketColor,
  tieColor,
  active,
  leaning,
  listening,
  listenTurn,
  speaking = false,
  reduced,
}: {
  palette: Palette;
  jacketColor: THREE.Color;
  tieColor: THREE.Color;
  active: boolean;
  leaning: boolean;
  listening: boolean;
  /** Dinlerken başın döneceği yön ve açı (radyan; + sağa). */
  listenTurn: number;
  speaking?: boolean;
  reduced: boolean;
}) {
  const torso = useRef<THREE.Group>(null);
  const head = useRef<THREE.Group>(null);
  // Kollar düz ceket kumaşı; gövdede gömlek, kravat, yaka ve iğne dokuya çizilidir (yüzeye tam oturur).
  // Işıma ceketin açık tonunda: spot altında ceket rengini korur.
  const jacket = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        color: jacketColor,
        roughness: 0.65,
        emissive: jacketColor.clone().lerp(palette.goldLight, 0.25),
        emissiveIntensity: 0.04,
      }),
    [palette, jacketColor],
  );
  const suit = useJacketTexture(jacketColor, tieColor, palette.ivory, palette.gold);
  const torsoMaterial = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        map: suit,
        roughness: 0.65,
        emissive: jacketColor.clone().lerp(palette.goldLight, 0.25),
        emissiveIntensity: 0.04,
      }),
    [palette, jacketColor, suit],
  );
  const skin = useRef<THREE.MeshStandardMaterial>(null);
  const glow = useRef(0.04);
  useEffect(
    () => () => {
      jacket.dispose();
      torsoMaterial.dispose();
    },
    [jacket, torsoMaterial],
  );
  const lean = useRef(0);
  const turn = useRef(0);
  const headColor = useMemo(() => palette.cream.clone().lerp(palette.walnut, 0.3), [palette]);

  useFrame((frame, delta) => {
    const t = frame.clock.getElapsedTime();
    const pulse = speaking && !reduced ? 0.12 + 0.1 * Math.sin(t * 7) : 0;
    const glowGoal = active ? 0.3 : 0.04;
    const leanGoal = leaning ? 0.13 : 0;
    const turnGoal = listening ? listenTurn : 0;
    glow.current = approach(glow.current, glowGoal, delta, reduced);
    lean.current = approach(lean.current, leanGoal, delta, reduced, 2);
    turn.current = approach(turn.current, turnGoal, delta, reduced, 2.5);
    const breath = reduced ? 0 : Math.sin(t * 1.6) * 0.012;
    if (torso.current) {
      torso.current.rotation.x = lean.current;
      torso.current.scale.set(1 + breath * 0.5, 1 + breath, 1 + breath * 0.5);
    }
    if (head.current) head.current.rotation.y = turn.current;
    jacket.emissiveIntensity = glow.current + pulse;
    torsoMaterial.emissiveIntensity = glow.current + pulse;
    if (skin.current) skin.current.emissiveIntensity = (glow.current + pulse) * 0.5;
    const settling =
      Math.abs(glow.current - glowGoal) + Math.abs(lean.current - leanGoal) + Math.abs(turn.current - turnGoal) > 0.002;
    if (settling || pulse > 0) frame.invalidate();
  });

  // Bel hizasında döner: eğilme belden olur.
  return (
    <group position={[0, 1.12, -0.62]}>
      <group ref={torso}>
        {/* Gövde: belden omuzlara ve boyna yumuşakça daralan tek parça; önden arkaya basık. İki büst
            aynı geometriyi paylaşır; biri kaldırılınca geometri atılmaz (dispose={null}). */}
        <mesh material={torsoMaterial} scale={[1, 1, 0.68]} geometry={BUST_TORSO} dispose={null} />
        {/* Kollar omuzdan kürsüye iner, eller masanın üstünde durur. */}
        {([-1, 1] as const).map((sideSign) => (
          <group key={sideSign}>
            <Limb
              from={[sideSign * 0.42, 0.86, 0]}
              to={[sideSign * 0.34, 0.2, 0.42]}
              radius={0.1}
              material={jacket}
            />
            <mesh position={[sideSign * 0.34, 0.2, 0.42]}>
              <sphereGeometry args={[0.085, 16, 12]} />
              <meshStandardMaterial color={headColor} roughness={0.7} />
            </mesh>
          </group>
        ))}
        <mesh position={[0, 1.18, 0]}>
          <cylinderGeometry args={[0.09, 0.1, 0.16, 16]} />
          <meshStandardMaterial color={headColor} roughness={0.7} />
        </mesh>
        <group ref={head} position={[0, 1.42, 0]}>
          <mesh scale={[1, 1.12, 1]}>
            <sphereGeometry args={[0.23, 24, 18]} />
            <meshStandardMaterial
              ref={skin}
              color={headColor}
              roughness={0.6}
              emissive={palette.goldLight}
              emissiveIntensity={0.04}
            />
          </mesh>
        </group>
      </group>
    </group>
  );
}

/** İki nokta arasında uzanan kapsül (kol). */
function Limb({
  from,
  to,
  radius,
  material,
}: {
  from: [number, number, number];
  to: [number, number, number];
  radius: number;
  material: THREE.Material;
}) {
  const [fx, fy, fz] = from;
  const [tx, ty, tz] = to;
  const { position, quaternion, length } = useMemo(() => {
    const a = new THREE.Vector3(fx, fy, fz);
    const b = new THREE.Vector3(tx, ty, tz);
    const dir = b.clone().sub(a);
    const len = dir.length();
    return {
      position: a.add(b).multiplyScalar(0.5),
      quaternion: new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.normalize()),
      length: len,
    };
  }, [fx, fy, fz, tx, ty, tz]);
  return (
    <mesh position={position} quaternion={quaternion} material={material}>
      <capsuleGeometry args={[radius, Math.max(0.01, length - radius), 4, 12]} />
    </mesh>
  );
}

/** Büstün gövde profili (yarıçap, yükseklik): bel, göğüs, omuz, boyun; Y ekseni çevresinde döndürülür. */
const BUST_TORSO = new THREE.LatheGeometry(
  [
    [0.3, 0],
    [0.34, 0.22],
    [0.4, 0.5],
    [0.45, 0.74],
    [0.47, 0.84],
    [0.44, 0.94],
    [0.34, 1.02],
    [0.18, 1.08],
    [0.11, 1.1],
    [0, 1.11],
  ].map(([r, y]) => new THREE.Vector2(r, y)),
  28,
  // Döndürme arkadan başlar: gövdenin önü (+z) dokunun ortasına (u = 0,5) düşer.
  Math.PI,
  Math.PI * 2,
);

/**
 * Ceket dokusu: ceket rengi zemin, önde gömleğin V'si, ortasında kravat, yaka kenarları ve altın iğne.
 * Doku koordinatı: u gövdenin çevresi (0,5 = ön), v profil noktası sırası (0 = bel, 1 = boyun).
 */
function useJacketTexture(jacket: THREE.Color, tie: THREE.Color, shirt: THREE.Color, pin: THREE.Color) {
  const texture = useMemo(() => {
    const canvas = document.createElement('canvas');
    canvas.width = 512;
    canvas.height = 512;
    const ctx = canvas.getContext('2d');
    if (ctx) {
      const css = (c: THREE.Color) => `#${c.getHexString()}`;
      const X = (u: number) => u * canvas.width;
      const Y = (v: number) => (1 - v) * canvas.height;
      ctx.fillStyle = css(jacket);
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      // Gömleğin V'si: boyun altından göğse.
      ctx.fillStyle = css(shirt);
      ctx.beginPath();
      ctx.moveTo(X(0.43), Y(0.76));
      ctx.lineTo(X(0.57), Y(0.76));
      ctx.lineTo(X(0.5), Y(0.38));
      ctx.closePath();
      ctx.fill();
      // Kravat.
      ctx.fillStyle = css(tie);
      ctx.beginPath();
      ctx.moveTo(X(0.49), Y(0.74));
      ctx.lineTo(X(0.51), Y(0.74));
      ctx.lineTo(X(0.517), Y(0.5));
      ctx.lineTo(X(0.5), Y(0.43));
      ctx.lineTo(X(0.483), Y(0.5));
      ctx.closePath();
      ctx.fill();
      // Yaka kenarları.
      ctx.strokeStyle = 'rgba(0, 0, 0, 0.28)';
      ctx.lineWidth = 5;
      ctx.beginPath();
      ctx.moveTo(X(0.42), Y(0.78));
      ctx.lineTo(X(0.5), Y(0.36));
      ctx.lineTo(X(0.58), Y(0.78));
      ctx.stroke();
      // Yaka iğnesi.
      ctx.fillStyle = css(pin);
      ctx.beginPath();
      ctx.arc(X(0.425), Y(0.55), 6, 0, Math.PI * 2);
      ctx.fill();
    }
    const t = new THREE.CanvasTexture(canvas);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 4;
    return t;
  }, [jacket, tie, shirt, pin]);
  useEffect(() => () => texture.dispose(), [texture]);
  return texture;
}

/**
 * Hakemin makamı: iki basamaklı bir kürsünün üstünde, konuşmacılardan yüksekte. Altın kenarlı masa,
 * tokmak ve yüksek, kemerli, altın çerçeveli bir koltuk. Koltuk boştur (hakem bir yapay zekâdır),
 * ama hep hafifçe ışır; değerlendirme sırasında parlar.
 */
function JudgeBench({ palette, active, reduced }: { palette: Palette; active: boolean; reduced: boolean }) {
  const plate = useLabelTexture('Hakem', '#35231f', '#cdb68a', '#b59a68');
  const chair = useRef<THREE.MeshStandardMaterial>(null);
  const crest = useRef<THREE.MeshStandardMaterial>(null);
  const glow = useRef(0.15);
  const wood = useMemo(() => palette.walnut.clone().lerp(palette.espresso, 0.3), [palette]);
  const darkWood = useMemo(() => palette.walnut.clone().lerp(palette.espresso, 0.55), [palette]);

  useFrame((frame, delta) => {
    const target = active ? 0.65 : 0.15;
    glow.current = approach(glow.current, target, delta, reduced);
    if (chair.current) chair.current.emissiveIntensity = glow.current;
    if (crest.current) crest.current.emissiveIntensity = 0.2 + glow.current;
    if (Math.abs(glow.current - target) > 0.002) frame.invalidate();
  });

  const gold = <meshStandardMaterial color={palette.gold} metalness={0.65} roughness={0.3} />;
  const DAIS = 0.64; // iki basamağın üstü

  return (
    <group position={[0, 0, JUDGE_Z]}>
      {/* İki basamak. */}
      <mesh position={[0, 0.16, 0]}>
        <boxGeometry args={[4.8, 0.32, 2.8]} />
        <meshStandardMaterial color={darkWood} roughness={0.6} />
      </mesh>
      <mesh position={[0, 0.33, 1.39]}>
        <boxGeometry args={[4.8, 0.03, 0.04]} />
        {gold}
      </mesh>
      <mesh position={[0, 0.48, -0.2]}>
        <boxGeometry args={[4.0, 0.32, 2.2]} />
        <meshStandardMaterial color={darkWood} roughness={0.6} />
      </mesh>
      <mesh position={[0, 0.65, 0.89]}>
        <boxGeometry args={[4.0, 0.03, 0.04]} />
        {gold}
      </mesh>

      {/* Makam masası: konuşma kürsülerinden yüksek. */}
      <mesh position={[0, DAIS + 0.5, 0.35]}>
        <boxGeometry args={[3.6, 1.0, 0.9]} />
        <meshStandardMaterial color={wood} roughness={0.5} />
      </mesh>
      <mesh position={[0, DAIS + 1.04, 0.35]}>
        <boxGeometry args={[3.8, 0.08, 1.05]} />
        {gold}
      </mesh>
      <mesh position={[0, DAIS + 0.05, 0.82]}>
        <boxGeometry args={[3.7, 0.1, 0.06]} />
        {gold}
      </mesh>
      <mesh position={[0, DAIS + 0.5, 0.805]}>
        <planeGeometry args={[1.3, 0.44]} />
        <meshStandardMaterial
          map={plate}
          roughness={0.6}
          emissive="#ffffff"
          emissiveMap={plate}
          emissiveIntensity={0.25}
        />
      </mesh>

      {/* Tokmak ve altlığı. */}
      <group position={[1.1, DAIS + 1.08, 0.35]}>
        <mesh position={[0, 0.03, 0]}>
          <cylinderGeometry args={[0.14, 0.15, 0.06, 24]} />
          <meshStandardMaterial color={darkWood} roughness={0.5} />
        </mesh>
        <mesh position={[-0.05, 0.12, 0]} rotation-z={Math.PI / 2}>
          <cylinderGeometry args={[0.06, 0.06, 0.24, 16]} />
          <meshStandardMaterial color={wood} roughness={0.45} />
        </mesh>
        <mesh position={[-0.05, 0.12, 0.2]} rotation-x={Math.PI / 2}>
          <cylinderGeometry args={[0.02, 0.02, 0.36, 8]} />
          <meshStandardMaterial color={wood} roughness={0.45} />
        </mesh>
      </group>

      {/* Makam koltuğu: yüksek, kemerli arkalık, altın çerçeve ve topuzlar. */}
      <group position={[0, DAIS, -0.75]}>
        <mesh position={[0, 0.5, 0.25]}>
          <boxGeometry args={[1.2, 0.14, 0.7]} />
          <meshStandardMaterial color={palette.burgundy} roughness={0.5} />
        </mesh>
        <mesh position={[0, 1.5, 0]}>
          <boxGeometry args={[1.3, 2.4, 0.25]} />
          <meshStandardMaterial
            ref={chair}
            color={palette.burgundy}
            roughness={0.45}
            emissive={palette.wine}
            emissiveIntensity={0.15}
          />
        </mesh>
        {/* Kemer: arkalığın üstündeki yarım daire (üst yarı; alt yarı arkalıkla çakışırdı). */}
        <mesh position={[0, 2.7, 0]} rotation-x={Math.PI / 2}>
          <cylinderGeometry args={[0.65, 0.65, 0.25, 32, 1, false, Math.PI / 2, Math.PI]} />
          <meshStandardMaterial color={palette.burgundy} roughness={0.45} />
        </mesh>
        <mesh position={[0, 2.7, 0.14]}>
          <torusGeometry args={[0.68, 0.045, 8, 48, Math.PI]} />
          {gold}
        </mesh>
        {[-1, 1].map((sideSign) => (
          <group key={sideSign}>
            <mesh position={[sideSign * 0.68, 1.35, 0.14]}>
              <cylinderGeometry args={[0.05, 0.06, 2.7, 12]} />
              {gold}
            </mesh>
            <mesh position={[sideSign * 0.68, 2.75, 0.14]}>
              <sphereGeometry args={[0.09, 16, 12]} />
              {gold}
            </mesh>
            {/* Kolçak. */}
            <mesh position={[sideSign * 0.62, 0.78, 0.35]}>
              <boxGeometry args={[0.14, 0.12, 0.75]} />
              <meshStandardMaterial color={darkWood} roughness={0.5} />
            </mesh>
          </group>
        ))}
        <mesh position={[0, 3.45, 0.14]}>
          <sphereGeometry args={[0.11, 16, 12]} />
          {gold}
        </mesh>
        {/* Arkalıktaki altın arma. */}
        <mesh position={[0, 2.55, 0.14]}>
          <circleGeometry args={[0.22, 32]} />
          <meshStandardMaterial
            ref={crest}
            color={palette.gold}
            metalness={0.6}
            roughness={0.3}
            emissive={palette.goldLight}
            emissiveIntensity={0.35}
          />
        </mesh>
      </group>
    </group>
  );
}

const CONE_VERTEX = /* glsl */ `
  varying vec2 vUv;
  varying vec3 vNormal;
  varying vec3 vView;
  void main() {
    vUv = uv;
    vNormal = normalize(normalMatrix * normal);
    vec4 mv = modelViewMatrix * vec4(position, 1.0);
    vView = normalize(-mv.xyz);
    gl_Position = projectionMatrix * mv;
  }
`;
const CONE_FRAGMENT = /* glsl */ `
  uniform vec3 uColor;
  uniform float uOpacity;
  varying vec2 vUv;
  varying vec3 vNormal;
  varying vec3 vView;
  void main() {
    float edge = pow(abs(dot(normalize(vNormal), normalize(vView))), 1.6);
    float fade = smoothstep(0.0, 0.18, vUv.y) * (0.35 + 0.65 * vUv.y);
    gl_FragColor = vec4(uColor, uOpacity * edge * fade);
  }
`;

const POOL_VERTEX = /* glsl */ `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;
const POOL_FRAGMENT = /* glsl */ `
  uniform vec3 uColor;
  uniform float uOpacity;
  varying vec2 vUv;
  void main() {
    float d = length(vUv - 0.5) * 2.0;
    gl_FragColor = vec4(uColor, uOpacity * (1.0 - smoothstep(0.15, 1.0, d)));
  }
`;

/**
 * Salonun genel ışıkları. Söz birindeyken kısılır: konuşmacı spot ışıkta kalır, salon gölgeye
 * çekilir, yanan koltuklar karanlıkta parlar. Bulanıklık yok; kimse silinmez.
 */
function SceneLights({ dimmed, reduced }: { dimmed: boolean; reduced: boolean }) {
  const ambient = useRef<THREE.AmbientLight>(null);
  const hemi = useRef<THREE.HemisphereLight>(null);
  const key = useRef<THREE.DirectionalLight>(null);
  const level = useRef(dimmed ? 0.35 : 1);

  useFrame((frame, delta) => {
    const goal = dimmed ? 0.35 : 1;
    level.current = approach(level.current, goal, delta, reduced, 1.8);
    if (ambient.current) ambient.current.intensity = 0.68 * level.current;
    if (hemi.current) hemi.current.intensity = 0.85 * level.current;
    if (key.current) key.current.intensity = 1.3 * level.current;
    if (Math.abs(level.current - goal) > 0.002) frame.invalidate();
  });

  return (
    <>
      <ambientLight ref={ambient} intensity={0.68} color="#ffe3c2" />
      <hemisphereLight ref={hemi} args={['#f0d9b0', '#2e1c15', 0.85]} />
      <directionalLight ref={key} position={[0, 12, 14]} intensity={1.3} color="#ffdfb4" />
    </>
  );
}

/** Konuşanın üstündeki ışık: bir spot ışık ve görünür ışık konisi; konuşan değişince söner/yanar. */
function Spot({
  palette,
  x,
  z,
  on,
  strong = false,
  reduced,
}: {
  palette: Palette;
  x: number;
  z: number;
  on: boolean;
  /** Söz bu konuşmacıdaysa ışık güçlenir ve zeminde bir ışık havuzu belirir. */
  strong?: boolean;
  reduced: boolean;
}) {
  const light = useRef<THREE.SpotLight>(null);
  const level = useRef(0);
  const pool = useRef(0);
  const poolUniforms = useMemo(
    () => ({ uColor: { value: palette.goldLight.clone() }, uOpacity: { value: 0 } }),
    [palette],
  );
  const uniforms = useMemo(
    () => ({ uColor: { value: palette.goldLight.clone() }, uOpacity: { value: 0 } }),
    [palette],
  );
  const target = useMemo(() => {
    const o = new THREE.Object3D();
    o.position.set(x, 0, z);
    return o;
  }, [x, z]);

  useFrame((frame, delta) => {
    const goal = on ? (strong ? 1.6 : 1) : 0;
    level.current = approach(level.current, goal, delta, reduced, 2.4);
    pool.current = approach(pool.current, strong ? 1 : 0, delta, reduced, 2);
    if (light.current) light.current.intensity = level.current * 5;
    uniforms.uOpacity.value = level.current * 0.22;
    poolUniforms.uOpacity.value = pool.current * 0.55;
    if (Math.abs(level.current - goal) > 0.002 || Math.abs(pool.current - (strong ? 1 : 0)) > 0.002) {
      frame.invalidate();
    }
  });

  return (
    <group>
      <primitive object={target} />
      <spotLight
        ref={light}
        position={[x, 9.5, z + 0.6]}
        target={target}
        angle={0.24}
        penumbra={0.7}
        decay={0}
        intensity={0}
        color={palette.goldLight}
      />
      {/* Zemindeki ışık havuzu: sözün kimde olduğunu salonun ortasında da gösterir. */}
      <mesh position={[x, 0.02, z + 0.2]} rotation-x={-Math.PI / 2}>
        <circleGeometry args={[2.4, 48]} />
        <shaderMaterial
          args={[
            {
              uniforms: poolUniforms,
              vertexShader: POOL_VERTEX,
              fragmentShader: POOL_FRAGMENT,
              transparent: true,
              depthWrite: false,
              blending: THREE.AdditiveBlending,
            },
          ]}
        />
      </mesh>
      <mesh position={[x, 4.75, z + 0.3]}>
        <coneGeometry args={[1.9, 9.5, 40, 1, true]} />
        <shaderMaterial
          args={[
            {
              uniforms,
              vertexShader: CONE_VERTEX,
              fragmentShader: CONE_FRAGMENT,
              transparent: true,
              depthWrite: false,
              blending: THREE.AdditiveBlending,
              side: THREE.DoubleSide,
            },
          ]}
        />
      </mesh>
    </group>
  );
}

/**
 * Kamera, plana yumuşakça kayar ve dönerek konuşana yaklaşır; beklerken çok hafif salınır ve
 * fareyi biraz izler (derinlik hissi). Az hareket isteniyorsa planlar arasında kesme yapılır.
 */
function CameraRig({
  shot,
  reduced,
  cinematic,
  still,
}: {
  shot: CameraShot;
  reduced: boolean;
  cinematic: boolean;
  still: boolean;
}) {
  const camera = useThree((s) => s.camera);
  const size = useThree((s) => s.size);
  const invalidate = useThree((s) => s.invalidate);
  // İlk kare doğrudan ilk planda başlar (giriş kubbeden açılır).
  const pos = useRef(new THREE.Vector3(...POSES[shot].pos));
  const look = useRef(new THREE.Vector3(...POSES[shot].look));
  const pointer = useRef({ x: 0, y: 0, sx: 0, sy: 0 });
  const sway = useRef(reduced ? 0 : 1);
  const goalPos = useMemo(() => new THREE.Vector3(), []);
  const goalLook = useMemo(() => new THREE.Vector3(), []);

  useEffect(() => {
    if (reduced) return;
    const onMove = (event: PointerEvent) => {
      pointer.current.x = (event.clientX / window.innerWidth) * 2 - 1;
      pointer.current.y = (event.clientY / window.innerHeight) * 2 - 1;
    };
    window.addEventListener('pointermove', onMove, { passive: true });
    return () => window.removeEventListener('pointermove', onMove);
  }, [reduced]);

  useEffect(() => invalidate(), [shot, size, invalidate]);

  useFrame((frame, delta) => {
    const pose = POSES[shot];
    goalLook.set(...pose.look);
    goalPos.set(...pose.pos);
    // Dar (dikey) ekranlarda kamera geri çekilir; salon yine sığar.
    const aspect = size.width / Math.max(size.height, 1);
    const pull = aspect < 1.5 ? Math.min(2.4, 1.5 / aspect) : 1;
    goalPos.sub(goalLook).multiplyScalar(pull).add(goalLook);

    const k = reduced ? 1 : 1 - Math.exp(-Math.min(delta, 0.1) * (cinematic ? 1.1 : 1.8));
    pos.current.lerp(goalPos, k);
    look.current.lerp(goalLook, k);

    const p = pointer.current;
    let driftX = 0;
    let driftY = 0;
    // Kamera fareyi hep biraz izler. Kendiliğinden salınım ise okurken ve yazarken yumuşakça söner.
    sway.current = approach(sway.current, reduced || still ? 0 : 1, delta, reduced, 1.5);
    if (!reduced) {
      p.sx += (p.x - p.sx) * Math.min(1, delta * 2);
      p.sy += (p.y - p.sy) * Math.min(1, delta * 2);
      const t = frame.clock.getElapsedTime();
      driftX = Math.sin(t * 0.13) * 0.3 * sway.current + p.sx * 0.45;
      driftY = Math.sin(t * 0.17) * 0.1 * sway.current - p.sy * 0.22;
    }
    camera.position.set(pos.current.x + driftX, pos.current.y + driftY, pos.current.z);
    camera.lookAt(look.current);
    if (pos.current.distanceToSquared(goalPos) > 1e-5 || look.current.distanceToSquared(goalLook) > 1e-5) {
      frame.invalidate();
    }
  });

  return null;
}
