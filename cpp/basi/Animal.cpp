//
// Created on 03/09/2021.
//

#include "Animal.h"
int Animal::numberOfAnimals = 0; // define static


void Animal::setAll(string species, string name, int weight){
    this -> species = species;
    this -> name = name;
    this -> weight = weight;
}

Animal::Animal(string species, string name, int weight){
    this->setAll(species, name, weight);
    Animal::numberOfAnimals ++;
}

Animal::~Animal() {cout << "Animal " << this->name << " removed" << endl;}

void Animal::toString(){
    cout << this->name << endl;
}



Dog::Dog(string name, int weight, string favoriteToy) : Animal("dog", name, weight){
    Dog::favoriteToy = favoriteToy;
}

