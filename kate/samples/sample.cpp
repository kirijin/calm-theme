// SPDX-License-Identifier: MIT
/**
 * @file demo.cpp - Documentation / CommentVar roles
 */
#include <vector>     // Preprocessor role
#include <string>

namespace calm {

template <typename T>
class Buffer {                       // DataType role
public:
    explicit Buffer(std::size_t n) : items_(n) {}   // Function, DataType, Variable

    void push(T item) {              // Function, Variable
        items_.emplace_back(item);   // Operator role
    }

private:
    std::vector<T> items_;           // DataType, Variable
};

} // namespace calm

int main(int argc, char** argv) {    // DataType(int), Function, Variable
    auto buf = new Buffer<double>(16);   // Keyword(auto,new), DataType, Float
    buf->push(3.14159);              // Function call, Float
    return 0;                        // Keyword(return), DecVal
}