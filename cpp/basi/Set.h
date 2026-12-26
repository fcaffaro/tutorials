//
// Created on 03/09/2021.
//

#ifndef HELLOWORLD_SET_H
#define HELLOWORLD_SET_H


class Set {
private:
    int min;
    int max;

public:
    Set(int, int);
    int getMin();
    int getMax();
    Set operator+(Set);
    void print();

    bool isIn(int);
};


#endif //HELLOWORLD_SET_H
