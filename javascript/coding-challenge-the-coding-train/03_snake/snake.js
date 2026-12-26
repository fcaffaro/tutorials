function Snake(){
    this.x = 0;
    this.y = 0;

    this.xspeed = 2;
    this.yspeed = 0;

    this.update = function(){
        this.x = (this.x + this.xspeed) % canvasWidth;
        this.y = (this.y + this.yspeed) % canvasHeight;
    }

    this.show = function(){
        fill(255)
        rect(this.x, this.y, 10, 10)
    }
}