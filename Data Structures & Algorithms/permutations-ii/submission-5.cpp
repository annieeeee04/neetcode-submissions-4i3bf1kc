class Solution {
public:
    vector<vector<int>> permuteUnique(vector<int>& nums) {
        unordered_map<int, int> count;
        int n = static_cast<int>(nums.size());
        vector<vector<int>> out;

        for (int x : nums) {
            count[x]++;
        }

        vector<int> path;
        function<void()> backtrack = [&]() {
            if (path.size() == nums.size()) {
                out.push_back(path);
                return;
            }

            for (auto& [x, remaining] : count) {
                if (remaining > 0) {
                    remaining--;
                    path.push_back(x);

                    backtrack();

                    path.pop_back();
                    remaining++;
                }
            }
        };

        backtrack();
        return out;
    }
};