let canvasWidth = 800
let canvasHeight = 800
let speed = 15


class Star {
    constructor() {
      this.x = 2*Math.random()*canvasWidth - canvasWidth;
      this.y = 2*Math.random()*canvasHeight - canvasHeight;
      this.z = Math.random()*canvasWidth;
      this.pz = this.z
      
    }

    update(){
        
        this.z = this.z - speed;
        
        if (this.z < 1){
            this.x = 2*Math.random()*canvasWidth - canvasWidth;
            this.y = 2*Math.random()*canvasHeight - canvasHeight;
            this.z = Math.random()*canvasWidth;
        }
    }

    show(){
        fill(255);
        noStroke();
        speed = (mouseX/canvasWidth) * 50;
        let sx = (this.x / this.z) * canvasWidth;
        let sy = (this.y / this.z) * canvasHeight;
        let r = 3 * this.z/canvasWidth;
        ellipse(sx, sy, r, r)
        this.pz = this.z;
        let px = (this.x / this.pz) * canvasWidth;
        let py = (this.y / this.pz) * canvasHeight;
        
        stroke(255)
        line(px, py, sx, sy)
        
    }
  }

  
let stars = Array(2000).fill().map(() => new Star());


function setup(){
    createCanvas(canvasWidth, canvasHeight)
}

function draw(){
    background(0);
    translate(canvasWidth/2, canvasHeight/2)
    stars.forEach(star => star.update());
    stars.forEach(star => star.show())
}