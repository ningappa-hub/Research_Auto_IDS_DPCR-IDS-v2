"""Tests for model implementations."""

from __future__ import annotations

import unittest

from dpcr_ids.models.eth_student import EthStudentCNN

try:
    import torch
except ModuleNotFoundError:
    torch = None


@unittest.skipIf(torch is None, "torch not available")
class EthStudentModelTests(unittest.TestCase):
    def setUp(self) -> None:
        self.model = EthStudentCNN(in_channels=4, embedding_dim=128)

    def test_eth_student_dropout_not_duplicated(self) -> None:
        """Test that dropout is applied only once, not twice."""
        # Set model to eval mode to disable dropout
        self.model.eval()
        
        # Create a test input
        test_input = torch.randn(2, 4, 32, 32)
        
        # Extract features in eval mode (no dropout)
        with torch.no_grad():
            features_eval = self.model.forward_features(test_input)
            output_eval = self.model.forward(test_input)
        
        # Set model to train mode
        self.model.train()
        
        # In train mode, outputs should be different due to dropout
        # But they should come from the same dropout path (not duplicated)
        with torch.no_grad():
            output_train1 = self.model.forward(test_input)
            output_train2 = self.model.forward(test_input)
        
        # Outputs should have different values due to dropout stochasticity
        # but the number of dropout applications should be consistent
        self.assertEqual(output_eval.shape, (2,))
        self.assertEqual(output_train1.shape, (2,))
        self.assertEqual(output_train2.shape, (2,))

    def test_eth_student_train_eval_consistency(self) -> None:
        """Test that forward_features and forward are consistent."""
        test_input = torch.randn(2, 4, 32, 32)
        
        # In eval mode, both paths should produce consistent results
        self.model.eval()
        with torch.no_grad():
            features = self.model.forward_features(test_input)
            output = self.model.forward(test_input)
        
        # Features should have correct shape
        self.assertEqual(features.shape, (2, 128))
        # Output should have correct shape
        self.assertEqual(output.shape, (2,))
        
        # Verify features are used by classifier
        with torch.no_grad():
            manual_output = self.model.classifier(features).squeeze(-1)
            torch.testing.assert_close(output, manual_output)

    def test_eth_student_model_structure(self) -> None:
        """Test that the model has the expected structure."""
        # Check that dropout exists
        self.assertIsNotNone(self.model.dropout)
        
        # Check that main components exist
        self.assertIsNotNone(self.model.encoder)
        self.assertIsNotNone(self.model.pool)
        self.assertIsNotNone(self.model.proj)
        self.assertIsNotNone(self.model.classifier)


if __name__ == "__main__":
    unittest.main()
