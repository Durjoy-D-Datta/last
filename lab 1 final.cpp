#include<bits/stdc++.h>
using namespace std;

bool isKey (string s) {

    string k[] ={ "int","float","using","namespace","std","return","cout" };
    for(string x : k) if(x==s) return true;
    return false;
}

int main () {

    string code , line;
    cout<<"Enter the code and end with ctrl z"<<endl;

    while (getline(cin,line)) code+=line+"\n";

    string single="" , multi="", clean="";
    bool inBlock = false;

    for (int i=0;i<code.size();i++) {
          if(!inBlock && code[i]=='/' && code[i+1]=='/'){
            
            while (i<code.size() && code[i]!='\n') single+=code[i++];
            single+="," ; continue;
          }

              if(!inBlock && code[i]=='/' && code[i+1]=='*'){
            i+=2; inBlock=true;
            while (i<code.size()) {
                if(code[i]=='*' && code[i+1]=='/') { i++; inBlock=false; break; }
                multi += code[i++];
            }
            
            multi+="," ; continue;
          }

          if(!inBlock) clean+=code[i];
        
    }

    //token

    set<string> keywords,constants,identyfiers,symbols,operators;
    string token;

    for(int i=0;i<clean.size();i++) {
         char c = clean[i];
        if (isalnum(c) || c=='_') token+=c;

        else {
            if(token!=""){
                if(isKey(token)) keywords.insert(token);
                else if (isdigit(token[0])) constants.insert(token);
                else identyfiers.insert(token);
                token="";
            }

       
        }
    }

       cout<<"\nSingle-line comments: "<<single<<"\n";
    cout<<"Multi-line comments: "<<multi<<"\n";
    cout<<"\nCode without comments:\n"<<clean<<"\n";
    cout<<"keywords: "; for(auto &x:keywords) cout<<x<<" "; cout<<"\n";
    cout<<"identifiers: "; for(auto &x:identyfiers) cout<<x<<" "; cout<<"\n";
    cout<<"operators: "; for(auto &x:operators) cout<<x<<" "; cout<<"\n";
    cout<<"constants: "; for(auto &x:constants) cout<<x<<" "; cout<<"\n";
    cout<<"symbols: "; for(auto &x:symbols) cout<<x<<" "; cout<<"\n";

}