############################################
# imports
############################################

from oligo_designer_toolsuite.database import OligoDatabase
from oligo_designer_toolsuite.oligo_specificity_filter import BaseSpecificityFilter
# TODO


############################################
# Model Filter Classes
############################################


class ModelSpecificityFilter(BaseSpecificityFilter):
    """
    TODO: Explanation
    """

    def __init__(
        self,
        filter_name: str,
        dir_output: str, # aus BaseSpecificityFilter
        model_id: str, # aus BaseSpecificityFilter
        remove_hits: bool, # soll der Filter die getroffenen Off-targets entfernen oder nur markieren?
        threshold: float,
        batch_size: int, # Anzahl an gleichzeitig zu berechnenden Oligos
        model_parameters: dict | None = None # modellspezifische Parameter als Dictionary
        # TODO
    ) -> None:
        """Constructor for the ModelSpecificityFilter class."""
        super().__init__() # ruft constructor von BaseSpecificityFilter auf
        self.filter_name = filter_name
        self.dir_output = dir_output
        self.model_id = model_id
        self.remove_hits = remove_hits
        self.threshold = threshold
        self.batch_size = batch_size
        self.model_parameters = model_parameters or {}
        
    def apply(
            self,
            oligo_database: OligoDatabase,
            sequence_type: str | None,
            n_jobs: int = 1,
        ) -> OligoDatabase:
        """
        TODO: Explanation
        """
        # Aufruf der Modelle
        # wenn model_id ubk, dann Fehler

