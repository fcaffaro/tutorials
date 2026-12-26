cmake_minimum_required(VERSION 3.0)
project(HelloWorld)

set(CMAKE_CXX_STANDARD 14)

add_executable(HelloWorld main.cpp Animal.cpp Animal.h Set.cpp Set.h)
