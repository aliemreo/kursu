import '@testing-library/jest-dom/vitest';
import { configure } from '@testing-library/react';

// findBy* and waitFor give up after 1 s by default. The mock API needs 300 ms per call, so on a
// busy machine a page could appear later than that and a correct test failed (#48).
configure({ asyncUtilTimeout: 5000 });
