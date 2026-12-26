//
// Created on 03/09/2021.
//

#ifndef HELLOWORLD_ANIMAL_H
#define HELLOWORLD_ANIMAL_H

#include <string>
#include <iostream>
using namespace std;

class Animal{
    private:
        string species;
        string name;
        int weight;
        int number;
        static int numberOfAnimals; // variable shared by all Animal
public:
    int getWeight() const;



    public:
        string getSpecies(){ return species; }
        string getName(){return name;}
        void setWeight(int kg) {weight = kg; }

        void setAll(string, string, int); // prototype

//        Animal(string name){ this->name = name; Animal::numberOfAnimals++;}
        Animal(string, string, int);
        Animal(){};
        ~Animal();

        static int getNumOfAnimals(){return numberOfAnimals;}
        int getNumber(){return number;}

        void toString();

        // method that will be overwritten
        virtual void getClass(){cout << "I-m an animal" << endl;}
};


class Dog : public Animal{
    private:
        string favoriteToy;
    public:
        Dog() : Animal(){}
        Dog(string, int, string);

        string getFavoriteToy(){return favoriteToy;}

        void getClass() override{
            cout << "I'm a dog!" << endl;
        }
};

#endif //HELLOWORLD_ANIMAL_H
