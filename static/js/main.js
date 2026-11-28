// static/js/main.js
const socket = io();
const canvas = document.getElementById('game-canvas');
const ctx = canvas.getContext('2d');

const grassImage = new Image();
grassImage.src = '/static/assets/textures/grass.png';

function resizeCanvas() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
}

socket.on('entities_update', (data) => {
    const entities = data.entities;
    const color_rgba = data.color_rgba;

    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (grassImage.complete) {
        ctx.drawImage(grassImage, 0, 0, canvas.width, canvas.height);
    }

    ctx.fillStyle = color_rgba;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.fillStyle = "#000";
    ctx.font = "16px Arial";
    ctx.textBaseline = "top";

    entities.forEach(entity => {
        const x = (entity.x / 100) * canvas.width;
        const y = (entity.y / 100) * canvas.height;

        ctx.beginPath();
        ctx.strokeStyle = "#000";
        ctx.lineWidth = 2;
        ctx.rect(x - 10, y - 10, 20, 20);
        ctx.stroke();
        ctx.closePath();

        ctx.fillText(entity.name, x - ctx.measureText(entity.name).width / 2, y);
    });
});

window.addEventListener('resize', resizeCanvas);
resizeCanvas();
