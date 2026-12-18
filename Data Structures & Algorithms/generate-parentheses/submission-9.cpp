class Solution {
public:
    vector<string> generateParenthesis(int n) {
        vector<string> out;
        string path;

        function<void(int, int)> backtrack = [&](int l, int r) {
            if (l == n && r == n) {
                out.push_back(path);
                return;
            }
            if (l < n) {
                path.push_back('(');
                backtrack(l+1, r);
                path.pop_back();
            } 
            if (r < l) {
                path.push_back(')');
                backtrack(l, r+1);
                path.pop_back();
            }
        };

        backtrack(0, 0);
        return out;
    }
};
