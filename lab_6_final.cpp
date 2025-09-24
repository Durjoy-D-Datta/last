#include <iostream>
#include <stack>
#include <string>
using namespace std;

int main() {
    string code, line;
    cout << "Enter your code (end with a single '.'): \n";
    while (getline(cin, line) && line != ".") {
        code += line + "\n";
    }

    // --- Check parentheses/braces ---
    stack<char> s;
    int lineNum = 1;
    for (char ch : code) {
        if (ch == '\n') lineNum++;
        if (ch == '(' || ch == '{') s.push(ch);
        else if (ch == ')') {
            if (s.empty() || s.top() != '(') {
                cout << "Error: Misplaced ')' at line " << lineNum << endl;
                return 0;
            }
            s.pop();
        }
        else if (ch == '}') {
            if (s.empty() || s.top() != '{') {
                cout << "Error: Misplaced '}' at line " << lineNum << endl;
                return 0;
            }
            s.pop();
        }
    }
    if (!s.empty()) {
        cout << "Error: Unbalanced parentheses/braces" << endl;
        return 0;
    }

    // --- Check missing semicolons ---
    lineNum = 1;
    string temp;
    for (char ch : code) {
        if (ch == '\n') {
            if (!temp.empty()) {
                char last = temp.back();
                // Lines ending with {, }, or ) don’t need semicolons
                if (last != ';' && last != '{' && last != '}' && last != ')') {
                    cout << "Error: Missing semicolon on line " << lineNum << endl;
                }
            }
            temp.clear();
            lineNum++;
        } else temp += ch;
    }

    cout << "No errors found!" << endl;
    return 0;
}
