//
// Created on 04/09/2021.
//
#include "List.h"
#include "iostream"
#include "string"
using namespace std;

class Person{
    public :
        int age;
        string name;
        Person(string name, int age) : name(name), age(age){};
        Person() : Person("<empty>", 0){};

};

std::ostream& operator<<(std::ostream &strm, const Person &a) {
    return strm << "Person (" << a.name << " - " << a.age << ")";
}

int main() {
    cout << "Hello"<< endl;
    LinkedList<int> *list = new LinkedList<int>();
    list->print();
    list->add(10);
    list->print();
    list->add(20);
    list->add(30);
    list->insert(15,2);
    list->print();

    list->reverse();
    list->print();

    int last = list->getTail();
    cout << last <<endl;

    int first = list->getHead();
    cout << first <<endl;
//
//    LinkedList<char> *list2 = new LinkedList<char>();
//    string word = "Hello";
//    for (int i = 0; i < word.length(); ++i) {
//        list2->add(word[i]);
//    }
//    list2->print();
    Person *p = new Person("Mario", 25);
    cout << p->name;
    LinkedList<Person> *l_person = new LinkedList<Person>();
    l_person->add(*p);
    l_person->print();


    return 0;
}