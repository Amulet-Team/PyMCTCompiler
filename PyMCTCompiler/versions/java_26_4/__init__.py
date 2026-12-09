from PyMCTCompiler.compilers.java_blockstate_compiler import JavaBlockstateCompiler
import os

compiler = JavaBlockstateCompiler(
    os.path.dirname(__file__),
    version=[26, 4, 0],
    version_max_known=[26, 4],
    version_max=[100, -1],
    parent_version="java_26_3",
    data_version=5136,
    data_version_max_known=5136,
    data_version_max=2147483647,
)
