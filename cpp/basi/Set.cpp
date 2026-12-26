//
// Created on 03/09/2021.
//

#include "Set.h"
#include "math.h"
#include <iostream>
using namespace std;


Set::Set(int min, int max) : min(min), max(max){

}


int Set::getMin() {
    return this->min;
}

int Set::getMax() {
    return this->max;
}


Set Set::operator+(Set o) {
    return Set(fmin(this->min, o.getMin()), fmax(this->max, o.getMax()));
}

void Set::print() {
    cout << "[" << min << ", " << max << "]" << endl;
}

bool Set::isIn(int n) {
    if (n >= this->min && n <= this->max)
        return true;

    return false;
}
