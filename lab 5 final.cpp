#include<bits/stdc++.h>
using namespace std;

struct symbol{


    string id , type , scope;
};

class symbolTab {
public:
    vector<symbol> table;

    void insert (string id, string type , string scope){
        table.push_back({id,type,scope});
    }

    void deleteid (string id ){
        for (auto it=table.begin(); it!=table.end(); it++) {
            if(it->id==id) {table.erase(it); return;}
        }
        cout<<"not found : "<<id<<endl;
    }

    void lookup (string id){
        for (auto &s : table){
            if(s.id==id) cout<<s.id<<" | "<<s.type<<" | "<<s.scope<<endl;
            return;
        }
        cout<<"not found : "<<id<<endl;
        
    }

      void display (){

        cout<<"identifier\t type\t scope"<<endl;
        for (auto &s : table){
            cout<<s.id<<" | "<<s.type<<" | "<<s.scope<<endl;
        }
       
        
    }
};

    int main () {

      string id , type , scope;
      symbolTab s;

      s.insert("x","int","global");
      s.insert("y","int","global");
      s.insert("z","int","global");

      s.display();
      s.deleteid("x");
      s.display();
      s.lookup("y");



    }

