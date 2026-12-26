var canvasWidth = 600;
var canvasHeight = 600
var s;

function setup(){
    createCanvas(canvasWidth, canvasHeight)
    s = new Snake();
}

function draw(){
    background(51);

    s.update();
    s.show()
}

function keyPressed(){
    if (keyCode === UP_ARROW){
        s.dir(0, -1)
    } else if (keyCode === DOWN_ARROW){
        s.dir(0, 1)
    } else if (keyCode === RIGHT_ARROW){
        s.dir(1, 0)
    } else if(keyCode === LEFT_ARRO){
        s.dir(-1, 0)
    }
}
