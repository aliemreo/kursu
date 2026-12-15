import { Alert } from './Alert';
import { Button } from './Button';
import { LogoMark } from './KursuLogo';

export function LoadingState({ label }: { label: string }) {
  return (
    <div className="state state--loading" role="status">
      <LogoMark className="state__mark" motion="loop" />
      <span>{label}</span>
    </div>
  );
}

interface ErrorStateProps {
  message: string;
  onRetry?: () => void;
}

export function ErrorState({ message, onRetry }: ErrorStateProps) {
  return (
    <Alert tone="error" title="Bir sorun oluştu">
      <p>{message}</p>
      {onRetry && (
        <div style={{ marginTop: 10 }}>
          <Button variant="secondary" onClick={onRetry}>
            Tekrar dene
          </Button>
        </div>
      )}
    </Alert>
  );
}