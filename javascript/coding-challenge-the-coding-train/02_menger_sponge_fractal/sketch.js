let canvasWidth = 800
let canvasHeight = 800
let a = 0
let b = new Box(0, 0, 0, canvasWidth/2);
let sponge = [b];

function setup(){
    createCanvas(canvasWidth, canvasHeight,WEBGL)

}

function draw(){
    background(51);
    stroke(255);
    noFill();
    lights();
    // Move camera to center
    // translate(canvasWidth/2, canvasHeight/2)
    rotateX(a);
    rotateY(a*0.4);
    rotateZ(a*0.4);
    
    sponge.forEach(b => b.show())
    a += 0.01

}

function mousePressed(){
    let generatedBoxes = [];
    sponge.forEach(b => {
        let generatedBoxesArray = b.generate();
        console.log(generatedBoxesArray)
        generatedBoxes = [...generatedBoxes, ...generatedBoxesArray]
    }
    );
    console.log(generatedBoxes)
    sponge = generatedBoxes;
    
}