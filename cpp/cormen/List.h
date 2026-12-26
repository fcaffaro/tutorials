//
// Created on 04/09/2021.
//

#ifndef CORMEN_C___LIST_H
#define CORMEN_C___LIST_H

#include <iostream>
using namespace std;

template <class T> struct Node{
    T data;
    Node<T>* p_next;
};

/// CLASS List
template <class T>
class List {
public:
    List();

    virtual void print() = 0;
    virtual void add(T) = 0;
    virtual void insert(T elem){insert(elem, 0);};
    virtual void insert(T, int) = 0;

//    Node<T>* getHead(){return head;}

protected:
    Node<T>* head;
    Node<T>* sentinel;

};


template<class T>
List<T>::List() {
    sentinel = new Node<T>();
    sentinel->p_next = nullptr;
    head = sentinel;
}



/// CLASS LinkedList
template <class T>
class LinkedList : public List<T>{
    private:
        int numElements;
        Node<T>* tail;


    public:
        LinkedList() : List<T>() {
            numElements=0;
            tail = this->head;
        };

        void print() override;
        void add(T) override;
        void insert(T, int) override;
        void reverse();

        T getTail();
        T getHead();

};



// add
template< class T >
void LinkedList< T >::add( T elem )
{
    Node<T>* temp = new Node<T>();
    temp->data = elem;
    temp->p_next = this->head;
    this->head = temp;

    if (this->numElements == 0){
        this->tail = temp;
    }
    numElements++;
}

// print
template< class T >
void LinkedList< T >::print(){
    cout << "Elements: " << endl;
    Node<T>* temp = this->head;
    int cnt = 0;
    while(temp->p_next != nullptr){
        cout << "[" << cnt++ << "] " << temp->data << endl;
        temp = temp->p_next;
    }
}

// insert
template< class T >
void LinkedList< T >::insert(T elem, int index){
    Node<T>* temp = this->head;
    int cnt = 0;
    while((cnt++ < index - 1) && (temp->p_next != nullptr)) temp = temp->p_next;

//    if (temp->p_next == nullptr) throw "Error";

    Node<T>* newNode = new Node<T>();
    newNode->data = elem;
    newNode->p_next = temp->p_next;
    temp->p_next = newNode;

}

template<class T>
T LinkedList<T>::getTail() {
    T obj = (T)this->tail->data;
    return obj;
}

template<class T>
T LinkedList<T>::getHead() {
    T obj = (T)this->head->data;
    return obj;
}

template<class T>
void LinkedList<T>::reverse() {
    Node<T>* current, *next, *prev;

    if (this->head == this->sentinel) return;

    current = this->head;
    prev = this->sentinel; // the list must still end with the sentinel
    this->tail = this->head;

    while(current != this->sentinel){
        next = current->p_next;
        current->p_next = prev;
        prev = current;
        current = next;
    }

    this->head = prev;
}

#endif //CORMEN_C___LIST_H
