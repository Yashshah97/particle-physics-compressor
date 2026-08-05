"""
Particle Physics Compression Tool: Benchmarks and Comparison Functions.

This module provides ratio benchmarks for the particle physics compression tool,
including functions to compare different encoding methods.
"""

import math
from typing import Callable, Dict, List

def calculate_ratio(original_size: int, compressed_size: int) -> float:
    """
    Calculate the compression ratio between two sizes.

    Args:
        original_size (int): The size of the original data.
        compressed_size (int): The size of the compressed data.

    Returns:
        float: The compression ratio.
    """
    if original_size == 0 or compressed_size == 0:
        return math.inf
    return original_size / compressed_size

def calculate_ratio_percent(original_size: int, compressed_size: int) -> float:
    """
    Calculate the percentage reduction in size due to compression.

    Args:
        original_size (int): The size of the original data.
        compressed_size (int): The size of the compressed data.

    Returns:
        float: The percentage reduction in size.
    """
    return 100 * calculate_ratio(original_size, compressed_size)

def compare_benchmarks(benchmark_results: Dict[str, List[float]]) -> None:
    """
    Compare benchmark results for different encoding methods.

    Args:
        benchmark_results (Dict[str, List[float]]): A dictionary of benchmark results,
            where each key is an encoding method and each value is a list of compression ratios.
    """
    for encoding_method, ratios in benchmark_results.items():
        average_ratio = sum(ratios) / len(ratios)
        print(f"Encoding Method: {encoding_method}")
        print(f"Average Ratio: {average_ratio:.2f}")
        print()

def run_benchmark(encoding_function: Callable[[bytes], bytes]) -> None:
    """
    Run a benchmark for the given encoding function.

    Args:
        encoding_function (Callable[[bytes], bytes]): The encoding function to benchmark.
    """
    data = b"Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
    encoded_data = encoding_function(data)
    original_size = len(data)
    compressed_size = len(encoded_data)
    ratio = calculate_ratio(original_size, compressed_size)
    print(f"Original Size: {original_size} bytes")
    print(f"Compressed Size: {compressed_size} bytes")
    print(f"Ratio: {ratio:.2f}")
