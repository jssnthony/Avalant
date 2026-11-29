// static/js/main.js
const socket = io();
const canvas = document.getElementById('game-canvas');
const ctx = canvas.getContext('2d');
const overlayCanvas = document.getElementById('overlay-canvas');
const overlayCtx = overlayCanvas.getContext('2d');

const UNIT_SIZE = 25;

const grassImage = new Image();
grassImage.src = '/static/assets/textures/grass.png';

function adjustAxysToUnit(x) {
    return Math.floor(x / UNIT_SIZE) * UNIT_SIZE;
}

function resizeCanvas() {
    // Tomar el tamaño completo de la ventana
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    overlayCanvas.width = window.innerWidth;
    overlayCanvas.height = window.innerHeight;

    // Calcular todas las unidades de 5x5 posibles en X y Y
    const unitsX = Math.floor(canvas.width / UNIT_SIZE);
    const unitsY = Math.floor(canvas.height / UNIT_SIZE);

    // Enviar al backend el tamaño en píxeles y el total de unidades
    socket.emit('map_resize', {
        width: canvas.width,
        height: canvas.height,
        units_x: unitsX,
        units_y: unitsY
    });
}

// Función optimizada para dibujar la cuadrícula de 5x5 en un solo trazado
function drawGrid() {
    ctx.beginPath();
    ctx.strokeStyle = "rgba(0, 0, 0, 0.08)"; // Casi transparente
    ctx.lineWidth = 0.5; // Línea súper fina

    // Líneas verticales cada 5px
    for (let x = 0; x <= canvas.width; x += UNIT_SIZE) {
        ctx.moveTo(x + 0.5, 0);
        ctx.lineTo(x + 0.5, canvas.height);
    }

    // Líneas horizontales cada 5px
    for (let y = 0; y <= canvas.height; y += UNIT_SIZE) {
        ctx.moveTo(0, y + 0.5);
        ctx.lineTo(canvas.width, y + 0.5);
    }

    ctx.stroke();
    ctx.closePath();
}

socket.on('connect', () => {
    resizeCanvas();
});

socket.on('entities_update', (data) => {
    const entities = data.entities;
    const color_rgba = data.color_rgba;

    // 1. Limpiar y dibujar fondo de pasto en pantalla completa
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (grassImage.complete) {
        ctx.drawImage(grassImage, 0, 0, canvas.width, canvas.height);
    }

    // 2. Capa de color según la fase del día
    ctx.fillStyle = color_rgba;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // 3. Dibujar la cuadrícula de unidades de 5x5
    drawGrid();

    // 4. Dibujar las entidades en el puro centro de su unidad
    ctx.font = "12px Arial";
    ctx.textBaseline = "bottom";

    entities.forEach(entity => {
        const x = entity.x;
        const y = entity.y;

        // Resaltar la unidad exacta de 5x5 que ocupa la entidad
        ctx.fillStyle = "rgba(255, 0, 0, 0.45)";
        ctx.fillRect(x - (UNIT_SIZE / 2), y - (UNIT_SIZE / 2), UNIT_SIZE, UNIT_SIZE);

        // Punto rojo en el centro matemático de la unidad (ej. 2.5, 2.5)
        ctx.fillStyle = "#FF0000";
        ctx.fillRect(x - 0.5, y - 0.5, 1, 1);

        // Líneas de visión desde el centro
        ctx.strokeStyle = "rgba(0, 0, 0, 0.35)";
        ctx.lineWidth = 1;
        entity.vision.forEach(line => {
            ctx.beginPath();
            ctx.moveTo(line.start[0], line.start[1]);
            ctx.lineTo(line.end[0], line.end[1]);
            ctx.stroke();
            ctx.closePath();
        });

        // Etiqueta con nombre y coordenada de unidad [unit_x, unit_y]
        ctx.fillStyle = "#000";
        const label = `${entity.name} [${entity.unit_x},${entity.unit_y}]`;
        ctx.fillText(label, x - ctx.measureText(label).width / 2, y - 6);
    });
});


// Configurar overlay canvas para seguir al principal
function setupOverlayCanvas() {
    overlayCanvas.width = canvas.width;
    overlayCanvas.height = canvas.height;
}

// Llamar al setup inicial y en cada redimensión
setupOverlayCanvas();
window.addEventListener('resize', () => {
    setupOverlayCanvas();
});

// Función para dibujar el resaltado
function highlightUnit(unitX, unitY) {
    overlayCtx.clearRect(0, 0, overlayCanvas.width, overlayCanvas.height);
    
    if (unitX === null || unitY === null) return;
    
    overlayCtx.strokeStyle = 'rgba(0, 255, 0, 0.8)';
    overlayCtx.lineWidth = 1;
    unitX = adjustAxysToUnit(unitX);
    unitY = adjustAxysToUnit(unitY);
    overlayCtx.strokeRect(unitX, unitY, UNIT_SIZE, UNIT_SIZE);
    console.log(`Resaltando unidad en: [${unitX}, ${unitY}]`);
}

// Eventos de mouse
let currentUnit = { x: null, y: null };

canvas.addEventListener('mousemove', (e) => {
    const rect = canvas.getBoundingClientRect();
    highlightUnit(e.clientX, e.clientY);
});

canvas.addEventListener('mouseleave', () => {
    currentUnit.x = null;
    currentUnit.y = null;
    highlightUnit(null, null);
});
window.addEventListener('resize', resizeCanvas);
resizeCanvas();
