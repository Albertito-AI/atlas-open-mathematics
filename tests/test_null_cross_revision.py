"""Run the Five Spheres v2 checks in normal test discovery."""
from research.null_cross.v2.test_boundaries import BoundaryTests
from research.null_cross.v2.test_strengthened import RecoveryTests

__all__ = ["BoundaryTests", "RecoveryTests"]
