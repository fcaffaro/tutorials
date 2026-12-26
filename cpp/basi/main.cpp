#include <iostream>
#include <string>
#include <iostream>
#include <vector>
#include <fstream>

#include "Animal.h"
#include "Set.h"
using namespace std;

int getFactorial(int number){
    if (number == 1) return 1;
    else return getFactorial(number - 1) * number;
}


void makeMeYoung(int *age){
    cout << "I used to be " << *age << endl;
    *age = 20;
}

void makeMeOld(int &age){
    age = 25;
}

void getClassOfAnimal(Animal *animal){
    animal->getClass();
}

template <class val> val add(val v1, val v2);
//template <class First, class Second, class Third> Third smaller(First v1, Second v2);
template <class First, class Second> First smaller(First v1, Second v2);


/*
 * Specialize template
 */
template <class T>
class Spunky{
public:
    Spunky(T x){
        cout << x << " is not a char!" << endl;
    }
};

template <>
class Spunky<char>{
public:
    Spunky(char x){
        cout << x << " is a char!" << endl;
    }
};




int main() {
    const float PI = 3.14;
    cout << "Hello, World! " << PI << endl;
    cout << "Size of float: " << sizeof(PI) << endl;



//    int randNum = (rand() % 10) +1;
//    int guessNum;
//    string inLine;
//
//    cout << "Guess the number: ";
//    getline(cin, inLine);
//    guessNum = stoi(inLine);
//
//    while(randNum != guessNum){
//        cout << "Wrong guess, try again...";
//        getline(cin, inLine);
//        guessNum = stoi(inLine);
//    }
//
//    cout << "Correct!" << endl;


    // Strings
//    string yourName;
//    cout << "Name: ";
//    getline(cin, yourName);
//
//    string wholeName = yourName.assign(yourName);
//    cout << wholeName << endl;
//
//    int lastNameIndex = yourName.find(' ',0);
//
//    string firstName;
//    firstName.assign(wholeName, 0, lastNameIndex);
//    cout << firstName << endl;
//    string lastName = yourName.assign(yourName, lastNameIndex+1, yourName.length()-1);
//    cout << lastName << endl;
//
//    wholeName.replace(0, 5, "Elea");
//    cout << wholeName << endl;

    cout << getFactorial(4) << endl;


    // Files
    string quote = "Chi fa da se… fa da se!";
    ofstream writer("quote.txt");

    if(!writer){
        cerr << "Error" << endl;
    } else {
        writer << quote << endl;
        writer.close();
    }

    string quote2 = "Occhio per occhio…. occhio per occhio!";
    ofstream writer2("quote.txt", ios::app);
    // ios::app -> append
    // ios::binary -> threat the file as binary
    // ios::trunc -> default
    // ios::out -> Open a file to write output

    if(!writer2){
        cerr << "Error" << endl;
    } else {
        writer2 << quote2 << endl;
        writer2.close();
    }


    char letter;
    ifstream reader("quote.txt");

    if(!reader){
        cerr << "Error" << endl;
    } else {
        for (int i = 0; ! reader.eof(); ++i) {
            reader.get(letter);
            cout << letter;
        }
    }


    //Exceptions
//    int number = 0;
//    try{
//        if (number != 0){
//            cout << 15/number;
//        } else throw(number);
//
//    } catch(int number){
//        cout << "Impossible to perform division by " << number << endl;
//    }


//    //Pointers
//    int myAge = 25;
//    int* agePtr = &myAge;
//
//    cout << "Address of pointer: " << agePtr << endl;
//    cout << "Value of pointer: "<< *agePtr << endl;
//
//    int numbers[10];
//    int badNums[3] = {4,7,12};
//    int *arrayPtr = badNums;
//
//    cout << "Address " << arrayPtr << " value " << *arrayPtr << endl;
//    cout << "Address " << ++arrayPtr << " value " << *arrayPtr << endl;
//
//    makeMeYoung(&myAge); //pointer
//    cout << "Now I am " << myAge << endl;
//
//    makeMeOld(myAge); //reference
//    cout << "Now I am " << myAge << endl;


//    Animal fred = Animal("dog", "Fred", 20);
//    cout << fred.getName() << endl;
//    fred.toString();
//
//    cout << "Number of animals: " << Animal::getNumOfAnimals()<< endl;
//
//    Dog idefix = Dog("Idefix", 11, "Pallina");
//    cout << "Number of animals: " << Animal::getNumOfAnimals()<< endl;
//    cout << idefix.getFavoriteToy() << endl;
//    cout << idefix.getSpecies() << endl;
//
//    Animal* animal = new Animal;
//    Dog* dog = new Dog;
//
//    animal->getClass();
//    dog->getClass();
//
//
//    // this works only with virtual
//    getClassOfAnimal(animal);
//    getClassOfAnimal(dog);


//    Set s1 = Set(5, 7);
//    Set s2 = Set(2, 6);

//    cout << "Set s1: ";
//    s1.print();
//    cout << "3 is in s1: " << s1.isIn(3) << endl;
//
//    cout << "Set s2: ";
//    s2.print();
//    cout << "3 is in s2: " << s2.isIn(3) << endl;
//
//    Set s3 = s1+s2;
//    cout << "Set s3: ";
//    s3.print();
//    cout << "3 is in s3: " << s3.isIn(3) << endl;


//    cout << add(1, 2) << endl;
//    cout << add(1.0, 2.0) << endl;
//    cout << smaller(1, 3.14);
//    cout << smaller(10, 3.14);

    Spunky<int> s_i(10);
    Spunky<double> s_f(10.01);
    Spunky<char> s_c('c');



    ofstream f_animals("animals.txt");
    cout << "Enter species, name, weight: (Ctrl+Z to quit)\n";

    string species, name;
    int weight;

    while(cin >> species >> name >> weight){
        f_animals << species << ", " << name << ", " << weight << "\n";
    }

    return 0;
}

template <class val> val add(val v1, val v2){

    return v1 + v2;
}

template <class First, class Second> First smaller(First v1, Second v2){
    if (v1 <= v2){
        return (First) v1;
    } else{
        return (Second) v2;
    }
}
