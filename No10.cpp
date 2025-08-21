//Implementation of Frame-Based Knowledge Representation Using Object-Oriented Programming in C++

#include <iostream>
#include <string>
using namespace std;

// Company Frame
class Company {
public:
    string name;
    string location;
Company(string n, string loc) {
        name = n;
        location = loc;
    }

    void display() {
        cout << "Company Name: " << name << endl;
        cout << "Location: " << location << endl;
    }
};

// Job Frame
class Job {
public:
    string title;
    float salary; // in lakhs
    Company* company;

    Job(string t, float s, Company* c) {
        title = t;
        salary = s;
        company = c;
    }

    void display() {
        cout << "Job Title: " << title << endl;
        cout << "Salary: " << salary << " lakhs/month" << endl;
        company->display();
    }
};

// Person Frame
class Person {
public:
    string name;
    string dob;
    float height; // in inches
    float weight; // in kg
    Job* job;

    Person(string n, string d, float h, float w, Job* j) {
        name = n;
        dob = d;
        height = h;
        weight = w;
        job = j;
    }

    void display() {
        cout << "Name: " << name << endl;
        cout << "Date of Birth: " << dob << endl;
        cout << "Height: " << height << " inch" << endl;
        cout << "Weight: " << weight << " kg" << endl;
        cout << "--- Job Details ---" << endl;
        job->display();
    }
};

// Main function
int main() {
    Company* c = new Company("ABC Company", "Kathmandu");
    Job* j = new Job("AI Researcher", 1.5, c);
    Person* p = new Person("Ram", "15th December 1990", 6, 75, j);

    cout << "----- Person Frame Representation -----" << endl;
    p->display();
    cout<<"Lab No: 10\nName:Ajay Tamang\nRoll No:94";

    // Freeing memory
    delete p;
    delete j;
    delete c;

    return 0;
}
