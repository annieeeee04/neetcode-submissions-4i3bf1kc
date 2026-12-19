class Solution {
public:
    bool makesquare(vector<int>& matchsticks) {
        int total = accumulate(matchsticks.begin(), matchsticks.end(), 0);

        if (total % 4 != 0) {
            return false;
        }

        int target = total / 4;
        vector<int> subset(4, 0);
        sort(matchsticks.rbegin(), matchsticks.rend());

        function<bool(int)> backtrack = [&](int i) -> bool {
            if (i == matchsticks.size()) {
                return true;
            }

            int stick = matchsticks[i];
            unordered_set<int> seen;
            for (int j = 0; j < 4; j++) {
                if (seen.count(subset[j])) {
                    continue;
                }
                seen.insert(subset[j]);

                if (subset[j] + stick <= target) {
                    subset[j] += stick;

                    if (backtrack(i + 1))
                        return true;

                    subset[j] -= stick;
                }
            }
            return false;
        };

        return backtrack(0);
    }
};