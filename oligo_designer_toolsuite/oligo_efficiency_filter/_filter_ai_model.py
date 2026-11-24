############################################
# imports
############################################

from oligo_designer_toolsuite.database import OligoDatabase
from oligo_designer_toolsuite.oligo_efficiency_filter import BaseScorer
from typing import Any
# TODO

############################################
# Model Filter Classes
############################################


class ModelEfficiencyFilter(BaseScorer): # musst du von BaseScorer oder SetScoringBase erben?
    """
    TODO: Explanation
    """

    def __init__(
        self,
        model_id: str,
        batch_size: int, # Anzahl an gleichzeitig zu berechnenden Oligos
        model_parameters: dict | None = None # modellspezifische Parameter als Dictionary
        # TODO
    ) -> None:
        """Constructor for the ModelEfficiencyFilter class."""
        super().__init__() # ruft constructor von BaseScorer auf
        self.model_id = model_id
        self.batch_size = batch_size
        self.model_parameters = model_parameters or {}
        
    def apply(
            self,
            oligo_database: OligoDatabase,
            region_id: str,
            oligo_id: str,
            sequence_type: str,
            **_: Any,
        ) -> float:
        """
        TODO: Explanation
        """
        # Aufruf der Modelle
        # wenn model_id ubk, dann Fehler

