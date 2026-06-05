#include<iostream>
using namespace std;
int main(){
    int marks;
    cout<<"Enter the marks";
    cin>>marks;
    if (marks>=90){
        cout<<"the grade is:A+";

    }

    else if(marks>=80){
        cout<<"the grade is:A";
    }
    else if(marks>=70){
        cout<<"the grade is:B";
    }
    else if(marks>=35){
        cout<<"the grade is:C";

    }
    else{
        cout<<"you are fail";
    }
    if(marks>75){
        if(marks>90){
            cout<<"congratulations"<<endl;
            cout<<"you are passed with first class";
        }
        else{
        cout<<"congratulations you passed";
      }  
    }
}