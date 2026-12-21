class Solution {
public:
    string longestDiverseString(int a, int b, int c) {
        priority_queue<pair<int, char>> maxHeap;
        if (a > 0) maxHeap.push({a, 'a'});
        if (b > 0) maxHeap.push({b, 'b'});
        if (c > 0) maxHeap.push({c, 'c'});

        string out = "";

        while (!maxHeap.empty()) {
            auto [cnt1, char1] = maxHeap.top();
            maxHeap.pop();

            int n = out.size();

            if (n > 1 && out[n-1] == char1 && out[n-2] == char1) {
                if (maxHeap.empty()) {
                    return out;
                }

                auto [cnt2, char2] = maxHeap.top();
                maxHeap.pop();

                out += char2;
                cnt2--;

                if (cnt2 > 0) {
                    maxHeap.push({cnt2, char2});
                }

                maxHeap.push({cnt1, char1});
            } else {
                out += char1;
                cnt1--;

                if (cnt1 > 0) {
                    maxHeap.push({cnt1, char1});
                }
            }
        }

        return out;
    }
};