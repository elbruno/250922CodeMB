/*
 * GitHub Copilot Demo: Basic Data Structures
 * ==========================================
 * 
 * This file demonstrates basic data structure implementations using GitHub Copilot.
 * Learn how to generate generic collections and algorithms in C#.
 * 
 * Copilot Tips:
 * - Use generic types for reusable data structures
 * - Implement IEnumerable for better integration
 * - Use proper exception handling
 */

using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;

namespace BasicDemos
{
    /// <summary>
    /// A simple generic stack implementation
    /// </summary>
    /// <typeparam name="T">Type of elements stored in the stack</typeparam>
    public class SimpleStack<T> : IEnumerable<T>
    {
        private readonly List<T> _items;

        /// <summary>
        /// Initializes a new instance of the SimpleStack class
        /// </summary>
        public SimpleStack()
        {
            // TODO: Use GitHub Copilot to initialize the stack
            // Hint: Use a List<T> to store stack elements
            _items = new List<T>();
        }

        /// <summary>
        /// Gets the number of elements in the stack
        /// </summary>
        public int Count => _items.Count;

        /// <summary>
        /// Gets a value indicating whether the stack is empty
        /// </summary>
        public bool IsEmpty => _items.Count == 0;

        /// <summary>
        /// Adds an item to the top of the stack
        /// </summary>
        /// <param name="item">Item to add to the stack</param>
        public void Push(T item)
        {
            // TODO: Use Copilot to implement push operation
            _items.Add(item);
        }

        /// <summary>
        /// Removes and returns the top item from the stack
        /// </summary>
        /// <returns>The top item from the stack</returns>
        /// <exception cref="InvalidOperationException">Thrown when the stack is empty</exception>
        public T Pop()
        {
            // TODO: Use Copilot to implement pop operation with error handling
            if (IsEmpty)
                throw new InvalidOperationException("Cannot pop from an empty stack");

            T item = _items[_items.Count - 1];
            _items.RemoveAt(_items.Count - 1);
            return item;
        }

        /// <summary>
        /// Returns the top item without removing it
        /// </summary>
        /// <returns>The top item from the stack</returns>
        /// <exception cref="InvalidOperationException">Thrown when the stack is empty</exception>
        public T Peek()
        {
            // TODO: Use Copilot to implement peek operation
            if (IsEmpty)
                throw new InvalidOperationException("Cannot peek into an empty stack");

            return _items[_items.Count - 1];
        }

        /// <summary>
        /// Removes all items from the stack
        /// </summary>
        public void Clear()
        {
            // TODO: Use Copilot to implement clear operation
            _items.Clear();
        }

        /// <summary>
        /// Returns an enumerator that iterates through the stack
        /// </summary>
        /// <returns>An enumerator for the stack</returns>
        public IEnumerator<T> GetEnumerator()
        {
            // TODO: Use Copilot to implement enumerator (iterate from top to bottom)
            for (int i = _items.Count - 1; i >= 0; i--)
            {
                yield return _items[i];
            }
        }

        IEnumerator IEnumerable.GetEnumerator()
        {
            return GetEnumerator();
        }
    }

    /// <summary>
    /// A simple generic queue implementation
    /// </summary>
    /// <typeparam name="T">Type of elements stored in the queue</typeparam>
    public class SimpleQueue<T> : IEnumerable<T>
    {
        private readonly List<T> _items;

        /// <summary>
        /// Initializes a new instance of the SimpleQueue class
        /// </summary>
        public SimpleQueue()
        {
            // TODO: Use GitHub Copilot to initialize the queue
            _items = new List<T>();
        }

        /// <summary>
        /// Gets the number of elements in the queue
        /// </summary>
        public int Count => _items.Count;

        /// <summary>
        /// Gets a value indicating whether the queue is empty
        /// </summary>
        public bool IsEmpty => _items.Count == 0;

        /// <summary>
        /// Adds an item to the rear of the queue
        /// </summary>
        /// <param name="item">Item to add to the queue</param>
        public void Enqueue(T item)
        {
            // TODO: Use Copilot to implement enqueue operation
            _items.Add(item);
        }

        /// <summary>
        /// Removes and returns the front item from the queue
        /// </summary>
        /// <returns>The front item from the queue</returns>
        /// <exception cref="InvalidOperationException">Thrown when the queue is empty</exception>
        public T Dequeue()
        {
            // TODO: Use Copilot to implement dequeue operation
            if (IsEmpty)
                throw new InvalidOperationException("Cannot dequeue from an empty queue");

            T item = _items[0];
            _items.RemoveAt(0);
            return item;
        }

        /// <summary>
        /// Returns the front item without removing it
        /// </summary>
        /// <returns>The front item from the queue</returns>
        /// <exception cref="InvalidOperationException">Thrown when the queue is empty</exception>
        public T Front()
        {
            // TODO: Use Copilot to implement front operation
            if (IsEmpty)
                throw new InvalidOperationException("Cannot peek into an empty queue");

            return _items[0];
        }

        /// <summary>
        /// Removes all items from the queue
        /// </summary>
        public void Clear()
        {
            // TODO: Use Copilot to implement clear operation
            _items.Clear();
        }

        /// <summary>
        /// Returns an enumerator that iterates through the queue
        /// </summary>
        /// <returns>An enumerator for the queue</returns>
        public IEnumerator<T> GetEnumerator()
        {
            // TODO: Use Copilot to implement enumerator (iterate from front to rear)
            return _items.GetEnumerator();
        }

        IEnumerator IEnumerable.GetEnumerator()
        {
            return GetEnumerator();
        }
    }

    /// <summary>
    /// A simple singly linked list implementation
    /// </summary>
    /// <typeparam name="T">Type of elements stored in the linked list</typeparam>
    public class SimpleLinkedList<T> : IEnumerable<T>
    {
        /// <summary>
        /// Represents a node in the linked list
        /// </summary>
        private class Node
        {
            public T Data { get; set; }
            public Node? Next { get; set; }

            public Node(T data)
            {
                Data = data;
                Next = null;
            }
        }

        private Node? _head;
        private int _count;

        /// <summary>
        /// Initializes a new instance of the SimpleLinkedList class
        /// </summary>
        public SimpleLinkedList()
        {
            // TODO: Use GitHub Copilot to initialize the linked list
            _head = null;
            _count = 0;
        }

        /// <summary>
        /// Gets the number of elements in the linked list
        /// </summary>
        public int Count => _count;

        /// <summary>
        /// Gets a value indicating whether the linked list is empty
        /// </summary>
        public bool IsEmpty => _head == null;

        /// <summary>
        /// Adds a new element at the beginning of the list
        /// </summary>
        /// <param name="data">Data to add to the list</param>
        public void PrependNode(T data)
        {
            // TODO: Use Copilot to implement prepend operation
            Node newNode = new Node(data)
            {
                Next = _head
            };
            _head = newNode;
            _count++;
        }

        /// <summary>
        /// Adds a new element at the end of the list
        /// </summary>
        /// <param name="data">Data to add to the list</param>
        public void AppendNode(T data)
        {
            // TODO: Use Copilot to implement append operation
            Node newNode = new Node(data);

            if (_head == null)
            {
                _head = newNode;
            }
            else
            {
                Node current = _head;
                while (current.Next != null)
                {
                    current = current.Next;
                }
                current.Next = newNode;
            }
            _count++;
        }

        /// <summary>
        /// Removes the first occurrence of the specified data from the list
        /// </summary>
        /// <param name="data">Data to remove</param>
        /// <returns>True if data was found and removed, false otherwise</returns>
        public bool Remove(T data)
        {
            // TODO: Use Copilot to implement remove operation
            if (_head == null)
                return false;

            if (EqualityComparer<T>.Default.Equals(_head.Data, data))
            {
                _head = _head.Next;
                _count--;
                return true;
            }

            Node current = _head;
            while (current.Next != null)
            {
                if (EqualityComparer<T>.Default.Equals(current.Next.Data, data))
                {
                    current.Next = current.Next.Next;
                    _count--;
                    return true;
                }
                current = current.Next;
            }

            return false;
        }

        /// <summary>
        /// Checks if the specified data exists in the list
        /// </summary>
        /// <param name="data">Data to search for</param>
        /// <returns>True if data is found, false otherwise</returns>
        public bool Contains(T data)
        {
            // TODO: Use Copilot to implement contains operation
            Node? current = _head;
            while (current != null)
            {
                if (EqualityComparer<T>.Default.Equals(current.Data, data))
                    return true;
                current = current.Next;
            }
            return false;
        }

        /// <summary>
        /// Removes all elements from the linked list
        /// </summary>
        public void Clear()
        {
            // TODO: Use Copilot to implement clear operation
            _head = null;
            _count = 0;
        }

        /// <summary>
        /// Converts the linked list to an array
        /// </summary>
        /// <returns>Array containing all elements from the linked list</returns>
        public T[] ToArray()
        {
            // TODO: Use Copilot to convert linked list to array
            T[] result = new T[_count];
            Node? current = _head;
            int index = 0;

            while (current != null)
            {
                result[index++] = current.Data;
                current = current.Next;
            }

            return result;
        }

        /// <summary>
        /// Returns an enumerator that iterates through the linked list
        /// </summary>
        /// <returns>An enumerator for the linked list</returns>
        public IEnumerator<T> GetEnumerator()
        {
            // TODO: Use Copilot to implement enumerator
            Node? current = _head;
            while (current != null)
            {
                yield return current.Data;
                current = current.Next;
            }
        }

        IEnumerator IEnumerable.GetEnumerator()
        {
            return GetEnumerator();
        }
    }

    /// <summary>
    /// Static class containing basic algorithm implementations
    /// </summary>
    public static class Algorithms
    {
        /// <summary>
        /// Performs binary search on a sorted array
        /// </summary>
        /// <typeparam name="T">Type of elements in the array</typeparam>
        /// <param name="array">Sorted array to search in</param>
        /// <param name="target">Value to search for</param>
        /// <returns>Index of target if found, -1 otherwise</returns>
        /// <example>
        /// BinarySearch(new int[] {1, 3, 5, 7, 9}, 5) returns 2
        /// </example>
        public static int BinarySearch<T>(T[] array, T target) where T : IComparable<T>
        {
            // TODO: Use GitHub Copilot to implement binary search algorithm
            int left = 0;
            int right = array.Length - 1;

            while (left <= right)
            {
                int mid = left + (right - left) / 2;
                int comparison = array[mid].CompareTo(target);

                if (comparison == 0)
                    return mid;
                else if (comparison < 0)
                    left = mid + 1;
                else
                    right = mid - 1;
            }

            return -1;
        }

        /// <summary>
        /// Sorts an array using bubble sort algorithm
        /// </summary>
        /// <typeparam name="T">Type of elements in the array</typeparam>
        /// <param name="array">Array to sort</param>
        /// <returns>New sorted array</returns>
        /// <example>
        /// BubbleSort(new int[] {64, 34, 25, 12}) returns {12, 25, 34, 64}
        /// </example>
        public static T[] BubbleSort<T>(T[] array) where T : IComparable<T>
        {
            // TODO: Use Copilot to implement bubble sort algorithm
            T[] result = new T[array.Length];
            Array.Copy(array, result, array.Length);

            int n = result.Length;
            for (int i = 0; i < n - 1; i++)
            {
                for (int j = 0; j < n - i - 1; j++)
                {
                    if (result[j].CompareTo(result[j + 1]) > 0)
                    {
                        // Swap elements
                        T temp = result[j];
                        result[j] = result[j + 1];
                        result[j + 1] = temp;
                    }
                }
            }

            return result;
        }

        /// <summary>
        /// Finds the maximum element in an array
        /// </summary>
        /// <typeparam name="T">Type of elements in the array</typeparam>
        /// <param name="array">Array to search</param>
        /// <returns>Maximum element in the array</returns>
        /// <exception cref="ArgumentException">Thrown when array is empty</exception>
        public static T FindMaximum<T>(T[] array) where T : IComparable<T>
        {
            // TODO: Use Copilot to implement maximum finding algorithm
            if (array.Length == 0)
                throw new ArgumentException("Array cannot be empty");

            T max = array[0];
            for (int i = 1; i < array.Length; i++)
            {
                if (array[i].CompareTo(max) > 0)
                    max = array[i];
            }

            return max;
        }

        /// <summary>
        /// Reverses an array in place
        /// </summary>
        /// <typeparam name="T">Type of elements in the array</typeparam>
        /// <param name="array">Array to reverse</param>
        public static void ReverseArray<T>(T[] array)
        {
            // TODO: Use Copilot to implement array reversal
            int start = 0;
            int end = array.Length - 1;

            while (start < end)
            {
                T temp = array[start];
                array[start] = array[end];
                array[end] = temp;

                start++;
                end--;
            }
        }
    }
}