/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Codec {
public:

    // Encodes a tree to a single string.
    string serialize(TreeNode* root) {
        if (root == nullptr) {
            return "";
        }

        queue<TreeNode*> q;
        q.push(root);
        string result;
        
        while (!q.empty()) {
            TreeNode* cur = q.front();
            q.pop();

            if (!result.empty()) {
                result += ",";
            }

            if (cur != nullptr) {
                result += to_string(cur->val);
                q.push(cur->left);
                q.push(cur->right);
            } else {
                result += "N";
            }
        }

        return result;
    }

    // Decodes your encoded data to tree.
    TreeNode* deserialize(string data) {
        if (data.empty()) {
            return nullptr;
        }

        stringstream ss(data);
        string value;
        getline(ss, value, ',');

        TreeNode* root = new TreeNode(stoi(value));
        queue<TreeNode*> q;
        q.push(root);

        while (!q.empty()) {
            TreeNode* cur = q.front();
            q.pop();

            getline(ss, value, ',');
            if (value != "N") {
                cur->left = new TreeNode(stoi(value));
                q.push(cur->left);
            }

            getline(ss, value, ',');
            if (value != "N") {
                cur->right = new TreeNode(stoi(value));
                q.push(cur->right);
            }
        }

        return root;
    }
};
